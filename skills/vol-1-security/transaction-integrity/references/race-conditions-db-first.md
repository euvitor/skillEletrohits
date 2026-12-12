# Race Conditions: Hierarquia Database-First

O padrão ingênuo **Read-Modify-Write** (`SELECT saldo` → `if (saldo >= valor)` em memória → `UPDATE saldo`) falha sob concorrência paralela: duas requisições leem o mesmo saldo antes de qualquer escrita acontecer.

## Hierarquia Obrigatória de Solução (do mais simples ao mais complexo)

### 1ª Preferência — Constraint Única (`UNIQUE INDEX`)
Quando a regra impede duplicidade por escopo (ex.: 1 uso de cupom por usuário, 1 aceite de convite, 1 inscrição por vaga):
- Crie a restrição no banco: `UNIQUE (user_id, coupon_id)`.
- Trate a exceção de violação de unicidade (`SQLSTATE 23505` no Postgres, erro `1062` no MySQL) na aplicação retornando HTTP `409 Conflict` (ou resposta idempotente).

### 2ª Preferência — Operação Atômica Condicional no Banco
Quando envolve decrementar/incrementar um valor numérico limitado (estoque, créditos, cota):
```sql
UPDATE produtos
SET estoque = estoque - :quantidade
WHERE id = :id AND estoque >= :quantidade;
```
- **Obrigatoriamente verifique `affected_rows`**: se for `0`, o recurso estava esgotado ou o registro não existe — rejeite a operação de forma controlada.

### 3ª Preferência — Transação com Lock de Linha (`SELECT ... FOR UPDATE`)
Quando a regra envolve múltiplas tabelas ou decisões complexas impossíveis em 1 SQL:
```sql
BEGIN;
SELECT saldo FROM carteiras WHERE id = :id FOR UPDATE;
-- validar saldo >= valor na aplicação
UPDATE carteiras SET saldo = saldo - :valor WHERE id = :id;
INSERT INTO lancamentos (...) VALUES (...);
COMMIT;
```
- Mantenha a transação curta; nunca faça chamadas HTTP externas dentro de uma transação com `FOR UPDATE` aberto.
- Em updates envolvendo 2+ contas (ex.: transferência A → B), bloqueie sempre em **ordem determinística de ID** (`ORDER BY id ASC`) para evitar *deadlocks*.

## Proteção de UX no Frontend (Complementar)

- Desabilite o botão no clique (`disabled` / `loading`), mas lembre: isso é **conforto de UX**, nunca garantia de integridade.
