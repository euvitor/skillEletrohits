# Testes Automatizados de Concorrência e Idempotência

Toda correção de race condition ou idempotência deve ser comprovada por testes contra o **banco de teste real** (nunca mockando ORM/banco).

## Cenário A — Repetição Sequencial (Retries)

1. Dispare a mesma requisição (mesmo `event_id` ou mesma `Idempotency-Key`) duas vezes em sequência.
2. Comprove que:
   - Ambas as respostas têm o status esperado (`200` para webhook; mesma resposta salva para `Idempotency-Key`);
   - O efeito colateral no banco (crédito adicionado, plano liberado, pedido criado, e-mail enfileirado) aconteceu **exatamente 1 vez**.

## Cenário B — Concorrência Paralela Real

Dispare 2 ou mais requisições simultâneas no mesmo instante contra um recurso com capacidade `1` (ou mesmo evento de webhook):

### Exemplo (TypeScript / Vitest / Jest)
```typescript
test('deve consumir estoque apenas uma vez sob requisições paralelas', async () => {
  const [r1, r2] = await Promise.all([
    createOrder({ productId, qty: 1 }),
    createOrder({ productId, qty: 1 }),
  ]);

  const ok = [r1, r2].filter(r => r.status === 200 || r.status === 201);
  const rejected = [r1, r2].filter(r => r.status === 409 || r.status === 400);

  expect(ok).toHaveLength(1);
  expect(rejected).toHaveLength(1);
  expect(await getProductStock(productId)).toBe(0);
});
```

### Equivalente em Outras Stacks
- **Java**: `ExecutorService` + `CountDownLatch` liberando todas as threads simultaneamente para maximizar colisão.
- **Python**: `asyncio.gather(...)` ou `ThreadPoolExecutor` com `threading.Barrier`.
- **Go**: `sync.WaitGroup` + canal de largada (`close(startCh)`) para sincronizar goroutines.
