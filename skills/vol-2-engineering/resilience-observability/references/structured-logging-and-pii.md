# Logs Estruturados, Rastreabilidade e Proteção de PII

## 1. Formato e Campos Essenciais

Prefira **logs estruturados (JSON)** em produção em vez de strings soltas (`console.log("erro:", e)`). Todo log relevante deve carregar contexto mínimo:
- `timestamp` (ISO-8601 UTC)
- `level` (`debug`, `info`, `warn`, `error`)
- `message` (descrição curta do evento)
- `requestId` / `correlationId` (e `traceId` se houver OpenTelemetry)
- `service` / `operation` e identificadores opacos (`orderId`, `tenantId`)
- `durationMs` (em operações de I/O ou requisições HTTP)

## 2. Uso Disciplinado de Níveis

- `ERROR`: falha que exige atenção humana ou interrompeu uma operação importante (inclua stack trace no log interno).
- `WARN`: anomalia recuperada (retry acionado, fallback usado, payload externo inesperado, limite próximo).
- `INFO`: marcos de negócio e ciclos de requisição (evite logar dentro de loops apertados).
- `DEBUG`: detalhes de diagnóstico desativados por padrão em produção.

## 3. Redação e Proteção de PII / LGPD

Configure redação automática (*redaction*) no logger para bloquear/mascarar chaves como:
- `password`, `senha`, `secret`, `token`, `authorization`, `cookie`, `apiKey`, `creditCard`, `cvv`, `cpf`.
- Nunca serializem objetos `req`/`res` inteiros no log sem filtro.
