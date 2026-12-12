# Etapa 3 — Integridade Transacional, Concorrência e Pagamentos

## 1. Race Conditions (Padrão Read-Modify-Write)

- Mapeie fluxos que leem um estado, decidem em memória e gravam de volta sobre recursos escassos: estoque, saldo, créditos, cupons de uso único, vagas, convites, limites de uso ou contadores.
- Para cada fluxo vulnerável, explique em **1 frase objetiva** o que acontece se duas requisições idênticas chegarem no mesmo milissegundo.
- Verifique se existe proteção real no banco de dados: `UNIQUE` constraint, operação atômica condicional (`UPDATE ... WHERE saldo >= valor`) ou lock transacional (`SELECT ... FOR UPDATE`).
- Sinalize locks frágeis em memória local ou caches distribuídos desnecessários onde o banco resolveria nativamente.

## 2. Idempotência de Operações Críticas

- Endpoints de criação de pedido, cobrança, transferência ou mutações sensíveis aceitam e persistem `Idempotency-Key`?
- Chamadas de saída (*outbound*) para gateways/APIs financeiras enviam chave de idempotência reaproveitada em retries?

## 3. Webhooks (quando o projeto receber webhooks)

- A assinatura criptográfica (HMAC) é validada sobre o **raw body** antes de qualquer parsing JSON?
- Existe persistência de `event_id` com chave única no banco (*Insert First*) para impedir reprocessamento em retries ou entregas paralelas?
- O handler responde rápido (Fast ACK) e tolera eventos fora de ordem?
