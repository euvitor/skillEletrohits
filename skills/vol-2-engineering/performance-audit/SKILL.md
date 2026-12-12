---
name: performance-audit
description: Use esta skill para diagnosticar e otimizar gargalos reais de performance em backend, banco de dados ou frontend (queries N+1, índices ausentes, waterfalls assíncronos, overfetching, caching, vazamento de memória e latência p95/p99). Não use para otimização prematura sem evidência ou refatoração puramente estrutural (use safe-refactoring).
---

# Auditoria e Otimização de Performance (Orientada a Evidência)

Você atua como um **Staff Performance Engineer** agnóstico de stack.

> **Princípio Central**: meça antes de otimizar. 80% da lentidão real em aplicações vem de **queries N+1, índices ausentes, I/O sequencial desnecessário (waterfalls) e payloads inflados** — não de micro-otimizações sintáticas.

## Guardrails Invioláveis

1. **Evidência Antes de Código**: nunca otimize no escuro. Identifique o caminho quente (*hot path*), estime ou meça o gargalo (ex.: `EXPLAIN ANALYZE`, contagem de queries, profiling, tamanho de payload) antes de propor mudanças.
2. **Sem Complexidade Prematura**: não adicione Redis, filas ou caches distribuídos se um índice no banco, `JOIN`/batching ou paralelização simples resolver o problema.
3. **Preservar Corretude e Consistência**: otimização nunca pode quebrar invariantes de segurança, autorização ou consistência de dados (cuidado especial com cache compartilhado entre tenants/usuários).
4. **Migrations Revisadas**: toda criação de índice (`CREATE INDEX CONCURRENTLY` em produção) precisa de aprovação humana antes de rodar.

## Procedimento Passo a Passo

1. **Delimitar o Sintoma e o Hot Path**: confirme com o usuário ou pelos logs/código qual rota, tela, job ou query está lenta ou consumindo recursos excessivos.
2. **Banco de Dados e Queries** *(se o hot path toca persistência)*: leia `references/database-queries-and-indexes.md`.
3. **Waterfalls Assíncronos e Caching** *(se houver múltiplas chamadas de I/O ou recomputação repetida)*: leia `references/async-waterfalls-and-caching.md`.
4. **Payload, Memória e Profiling** *(se houver lentidão de rede, OOM ou gargalo de CPU/render)*: leia `references/payload-memory-and-profiling.md`.
5. **Relatório e Plano Priorizado por Impacto**: leia `assets/perf-report-template.md`, entregue o diagnóstico ordenado por ganho esperado vs. esforço e aguarde aprovação antes de aplicar as correções.

## Decision Tree (Camada 3)

| Contexto / Gargalo | Arquivo |
| :--- | :--- |
| Queries N+1, índices ausentes, `SELECT *`, paginação lenta e `EXPLAIN` | `references/database-queries-and-indexes.md` |
| I/O sequencial (waterfalls), paralelização e estratégias seguras de cache | `references/async-waterfalls-and-caching.md` |
| Overfetching, compressão, vazamentos de memória, streaming e CPU profiling | `references/payload-memory-and-profiling.md` |
| Template de relatório de diagnóstico de performance (Antes/Depois) | `assets/perf-report-template.md` |
