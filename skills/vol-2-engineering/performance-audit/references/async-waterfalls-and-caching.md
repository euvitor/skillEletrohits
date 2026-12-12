# Waterfalls Assíncronos e Caching Seguro

## 1. Eliminando Waterfalls (I/O Sequencial Desnecessário)

Quando 2 ou mais operações de I/O (queries independentes, chamadas a serviços distintos) **não dependem uma da outra**, nunca aguarde em série:
- **Node/TS**: `await Promise.all([fetchA(), fetchB()])`
- **Python**: `await asyncio.gather(fetch_a(), fetch_b())`
- **Java**: `CompletableFuture.allOf(...)` ou Virtual Threads / Structured Concurrency
- **Go**: `errgroup.Group`

Além disso, **cheque condições baratas em memória antes de fazer I/O** (early exit) e adie `await` apenas para o ramo que realmente precisa do dado.

## 2. Caching com Critério (Sem Armadilhas de Segurança)

Antes de introduzir cache, responda a 3 perguntas:
1. **Qual é a taxa de leitura vs. escrita?** Cache só compensa em dados muito lidos e pouco alterados (ou computação cara repetitiva).
2. **Qual a estratégia de invalidação e TTL?** Defina TTL explícito ou invalidação por evento/tag — nunca deixe cache infinito sem plano de expiração.
3. **O dado é público ou privado por usuário/tenant?**
   - ⚠️ **Risco crítico**: jamais armazene dados privados em cache compartilhado sem incluir `tenantId` / `userId` na chave de cache (e respeitar `Cache-Control: private, no-store` em respostas HTTP sensíveis).

## 3. Prevenção de Cache Stampede

Em chaves muito quentes sob alta carga, evite que centenas de requisições simultâneas reconstruam o mesmo valor ao expirar usando *singleflight* / deduplicação em voo ou expiração escalonada (*jitter*).
