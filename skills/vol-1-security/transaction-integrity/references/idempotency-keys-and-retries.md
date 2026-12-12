# Idempotência em Endpoints Críticos e Chamadas Outbound

## 1. Endpoints Inbound da Aplicação (Checkout, Transferência, Criação Crítica)

Permita que o cliente reenvie uma requisição em caso de timeout sem duplicar o efeito colateral:

1. Aceite o cabeçalho HTTP `Idempotency-Key` (UUID v4 ou identificador opaco gerado por intenção do usuário).
2. Crie tabela dedicada com chave única composta por escopo do usuário (`UNIQUE (actor_id, idempotency_key)`):
   ```sql
   CREATE TABLE idempotency_records (
       actor_id VARCHAR(128) NOT NULL,
       idempotency_key VARCHAR(128) NOT NULL,
       request_hash VARCHAR(64) NOT NULL,
       status VARCHAR(20) NOT NULL, -- IN_PROGRESS | COMPLETED
       response_status INT,
       response_body TEXT,
       created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
       PRIMARY KEY (actor_id, idempotency_key)
   );
   ```
3. Fluxo ao receber a requisição:
   - Tente inserir o registro como `IN_PROGRESS` (**Insert First**).
   - Se já existir com `request_hash` diferente → retorne **HTTP 422** (mesma chave reutilizada com payload diferente).
   - Se já existir e ainda estiver `IN_PROGRESS` → retorne **HTTP 409 Conflict** (ou `425 Too Early`).
   - Se já existir como `COMPLETED` → retorne exatamente `response_status` e `response_body` salvos sem reexecutar a operação.
4. Defina política de expiração (ex.: 24–72h) conforme a janela de retry do domínio.

## 2. Chamadas de Saída para Gateways e APIs Externas (Outbound)

Ao criar cobranças, assinaturas, transferências ou estornos em provedores externos:
- Derive ou persista uma chave estável ligada à intenção de negócio (ex.: `order_{orderId}_charge_v1`) **antes** da primeira tentativa.
- Em caso de timeout ou erro 5xx, **reaproveite exatamente a mesma chave** no retry — nunca gere um novo UUID a cada tentativa.
- Nunca use PII (CPF, e-mail, nome) na composição da chave.
