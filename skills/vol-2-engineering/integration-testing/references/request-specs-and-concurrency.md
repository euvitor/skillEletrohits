# Escrita de Request Specs, Mocks de Borda e Concorrência

## 1. O que Exercitar de Verdade vs. O que Mockar

| Exercitar de Verdade (Proibido Mockar) | Simular com Mock / Stub (Borda Externa) |
| :--- | :--- |
| Rotas HTTP / Controllers / Server Actions | Gateways de pagamento (Stripe, Pagar.me, Asaas) |
| Banco de dados, queries, migrations, constraints e triggers | Serviços de envio de e-mail / SMS / Push |
| Validação de schemas/DTOs e middlewares de auth/authz | APIs terceiras de consulta (CEP, antifraude, LLMs) |
| Policies de acesso / RLS | Relógio do sistema (quando testar expiração/TTL) |

## 2. Padrão de Asserção Completa

Não valide apenas `status === 200`:
1. Verifique o **status HTTP** e o **contrato do corpo** da resposta;
2. Consulte diretamente o **estado resultante no banco de dados** (efeito colateral real);
3. Confirme que efeitos colaterais proibidos **não** ocorreram nos cenários de erro.

## 3. Concorrência e Isolamento (IDOR)

- **Concorrência**: dispare chamadas simultâneas (`Promise.all`, `CountDownLatch`, `asyncio.gather`, `sync.WaitGroup`) sobre o mesmo recurso e valide que apenas 1 consome o recurso enquanto a outra falha de forma controlada.
- **IDOR**: crie dois usuários/tenants reais (`userA`, `userB`) e confirme que o token de `userA` não lê nem altera recursos de `userB`.

## 4. Teste de Fumaça E2E (Opcional)

Apenas se expressamente aprovado pelo usuário, adicione 1 único smoke test ponta a ponta (ex.: Playwright) cobrindo somente a jornada vital principal (ex.: Cadastro → Login → Ação Principal).
