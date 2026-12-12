# Hardening de Webhooks de Pagamento e Eventos Externos

> Carregue este guia **apenas** quando o projeto receber webhooks de gateways de pagamento ou provedores externos (Stripe, Pagar.me, Asaas, Mercado Pago, etc.).

## 1. Validação de Assinatura com Raw Body

- Valide a assinatura criptográfica (ex.: `stripe-signature`, HMAC-SHA256) usando o **corpo bruto (raw bytes/string)** da requisição HTTP.
- Nunca faça parsing JSON antes da validação: re-serializar o objeto altera espaços/ordem de chaves e invalida o HMAC.

## 2. Reserva Atômica do Evento ("Insert First")

Crie uma tabela de deduplicação com o ID único gerado pelo provedor como chave primária:
```sql
CREATE TABLE processed_webhook_events (
    event_id VARCHAR(255) PRIMARY KEY,
    provider VARCHAR(50) NOT NULL,
    event_type VARCHAR(100) NOT NULL,
    status VARCHAR(30) NOT NULL,
    processed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```
1. Antes de executar qualquer regra de negócio (liberar plano, adicionar crédito, enviar e-mail), insira `event_id` na tabela.
2. Em caso de violação de unicidade (`23505`): **retorne HTTP 200 OK imediatamente** e interrompa o fluxo. O provedor encerrará os retries sem efeito colateral duplicado.

## 3. Chegada Fora de Ordem (Out-of-Order Delivery)

- Webhooks não garantem ordem (`invoice.paid` pode chegar antes de `subscription.created`).
- Nunca confie cegamente no snapshot antigo do payload para transições críticas: quando houver ambiguidade de estado, consulte o estado autoritativo atual na API oficial do provedor ou aplique máquina de estados monotônica (ignorar eventos com timestamp/versão anterior ao estado atual).

## 4. Fast ACK

- Responda HTTP `2xx` em poucos segundos (< 2–3s) para evitar timeouts e enxurrada de retries do gateway.
- Se houver pós-processamento pesado (PDF, CRM, e-mails em lote) e o projeto já tiver fila/worker, delegue após registrar o evento.
