# Fronteiras de Erros e Contratos Consistentes

## 1. Erros Operacionais vs. Bugs de Programação

Separe claramente os dois mundos:
- **Erros Operacionais / de Domínio** (esperados): validação inválida (`400`/`422`), não autenticado (`401`), sem permissão (`403`), recurso inexistente (`404`), conflito de estado (`409`), serviço externo indisponível (`502`/`503`).
- **Bugs / Exceções Inesperadas** (`500`): `NullPointerException`, erro de sintaxe SQL, falha interna não prevista.

## 2. Handler Global Único de Erros

Centralize a tradução de exceções na fronteira HTTP/RPC (middleware global, `@ControllerAdvice`, exception handler):
1. Logue detalhes técnicos completos (com `requestId` e stack trace para `5xx`) no servidor;
2. Devolva ao cliente um payload padronizado, seguro e acionável (ex.: RFC 9457 *Problem Details* ou contrato equivalente do projeto):
   ```json
   {
     "code": "RESOURCE_CONFLICT",
     "message": "Este registro já foi processado.",
     "requestId": "req_01J..."
   }
   ```
3. Para erros `500`, sempre devolva mensagem genérica amigável + `requestId` para suporte — nunca exponha detalhes internos do servidor.

## 3. Saúde e Desligamento Limpo (Graceful Shutdown)

- Exponha endpoints distintos de saúde quando aplicável: **liveness** (processo vivo) vs. **readiness** (pronto para tráfego / dependências críticas acessíveis).
- Trate `SIGTERM`/`SIGINT` fechando novas conexões, drenando requisições em voo e encerrando pools de banco com segurança.
