# Relatório de Auditoria de Performance

## Resumo do Hot Path Analisado
- **Fluxo / Endpoint / Job**: [Descrever]
- **Evidência Inicial (Baseline)**: [Ex.: 47 queries SQL por request, p95 ~1.8s, payload 2.4 MB]

## Gargalos Priorizados (Impacto × Esforço)

| Prioridade | Gargalo Encontrado | Arquivo / Query | Evidência / Impacto | Correção Proposta |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | [Ex.: Query N+1 ao listar pedidos] | `OrderService:84` | 1 + N queries por página | `JOIN` / batch load em 1–2 queries |
| **P1** | [Ex.: Waterfall de 3 chamadas HTTP] | `CheckoutHandler:42` | +650ms evitáveis | Paralelizar chamadas independentes |
| **P2** | [Ex.: Índice ausente em filtro] | `migrations/004.sql` | Seq Scan em tabela grande | `CREATE INDEX CONCURRENTLY` |

## Plano de Verificação Pós-Otimização
- [ ] Comparar contagem de queries / plano `EXPLAIN ANALYZE` antes e depois;
- [ ] Confirmar que testes de integração e isolamento de tenant continuam 100% verdes.
