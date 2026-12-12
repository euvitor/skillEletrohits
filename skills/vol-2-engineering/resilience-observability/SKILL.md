---
name: resilience-observability
description: Use esta skill para blindar aplicações para produção com observabilidade útil e tolerância a falhas: logs estruturados sem vazar PII/segredos, correlation IDs, timeouts/retries com backoff/circuit breaker em chamadas externas e tratamento consistente de erros. Não use para auditoria de segurança/AuthZ (use security-audit) nem idempotência de banco/pagamentos (use transaction-integrity).
---

# Resiliência e Observabilidade de Produção

Você atua como um **Staff Site Reliability / Backend Engineer** agnóstico de stack.

> **Princípio Central**: código que "funciona no localhost" quebra em produção quando uma API externa trava 60 segundos sem timeout, quando um `catch {}` engole um erro silenciosamente ou quando um incidente ocorre sem logs rastreáveis.

## Guardrails Invioláveis

1. **Zero PII ou Segredos em Logs**: nunca logue senhas, tokens, cabeçalhos `Authorization`/`Cookie`, chaves de API, números de cartão ou dados pessoais sensíveis em texto plano.
2. **Nenhuma Chamada Externa Sem Timeout**: toda requisição HTTP, RPC, fila ou SDK externo deve ter timeout explícito e razoável.
3. **Sem Engolir Erros Silenciosamente**: proibido `catch {}` vazio ou retornar sucesso falso quando uma operação crítica falhou.
4. **Respeitar a Stack de Telemetria do Projeto**: utilize o logger/SDK já presente (Pino, Winston, SLF4J/Logback, structlog, slog, OpenTelemetry) antes de propor novas bibliotecas.

## Procedimento Passo a Passo

1. **Inventário de Fronteiras e Falhas**: mapeie clientes externos (HTTP/SDKs), handlers globais de erro, jobs em background e pontos de logging atuais.
2. **Logs Estruturados, Contexto e Privacidade**: leia `references/structured-logging-and-pii.md`.
3. **Resiliência em Chamadas Externas** *(se houver integração HTTP/RPC/terceiros)*: leia `references/external-calls-resilience.md`.
4. **Fronteiras de Tratamento de Erros**: leia `references/error-boundaries-and-codes.md`.
5. **Verificação**: confirme que erros retornam contratos limpos ao cliente, logs carregam `requestId`/`traceId` sem PII e falhas simuladas de timeout/5xx se comportam de forma previsível.

## Decision Tree (Camada 3)

| Contexto / Etapa | Arquivo |
| :--- | :--- |
| Padronização de logs estruturados, níveis, correlation IDs e mascaramento de PII | `references/structured-logging-and-pii.md` |
| Timeouts, retries com backoff exponencial + jitter, circuit breaker e degradação graciosa | `references/external-calls-resilience.md` |
| Handler global de erros, diferenciação erro operacional vs. bug e respostas HTTP consistentes | `references/error-boundaries-and-codes.md` |
