# Resiliência em Chamadas Externas (Timeouts, Retries e Fallbacks)

## 1. Timeouts Obrigatórios

- Defina **timeout de conexão** (ex.: 2–5s) e **timeout de leitura/total** compatível com o SLA da rota (ex.: 5–15s para APIs síncronas; valores maiores apenas em jobs assíncronos).
- Em chamadas em cascata (A → B → C), garanta que o timeout interno seja menor que o timeout do chamador externo.

## 2. Retries Seguros (Só Onde Faz Sentido)

- **Quando fazer retry**: erros transitórios de rede, timeout, HTTP `429 Too Many Requests` (respeitando `Retry-After`) e HTTP `502`/`503`/`504`.
- **Quando NÃO fazer retry**: erros `4xx` do cliente (`400`, `401`, `403`, `404`, `422`) — repetir nunca conserta payload inválido.
- **Mutações não-idempotentes**: **nunca** faça retry automático em `POST` de cobrança/criação sem `Idempotency-Key` (veja `transaction-integrity`).
- **Backoff Exponencial + Jitter**: use limite baixo de tentativas (ex.: máx. 2–3) com espera crescente + aleatoriedade (*jitter*) para não causar tempestade de retries (*thundering herd*).

## 3. Isolamento e Degradação Graciosa

- **Circuit Breaker** (em serviços com tráfego relevante): interrompa chamadas temporariamente quando um provedor externo estiver claramente fora do ar, falhando rápido em vez de esgotar threads/conexões.
- **Separação Crítico vs. Não-Crítico**: falha em telemetria, analytics, CRM ou enriquecimento opcional **nunca** deve derrubar o fluxo principal (capture, logue em `WARN` e siga adiante).
