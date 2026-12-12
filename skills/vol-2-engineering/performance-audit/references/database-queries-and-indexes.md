# Banco de Dados: Queries N+1, Índices e Paginação

## 1. Detecção e Eliminação de Queries N+1

- Procure por laços (`for`, `map`, `stream().map`, list comprehensions) que executam `findById`, `select` ou lazy loading de ORM para cada item de uma lista.
- **Correção**:
  - Use `JOIN`, `IN (...)` em lote (*batch loading*), `DataLoader` ou `JOIN FETCH` / `include` / `prefetch_related` explícitos.
  - Em ORMs com lazy loading padrão (JPA/Hibernate, SQLAlchemy, ActiveRecord), verifique se serializar a entidade dispara queries ocultas.

## 2. Índices e Planos de Execução (`EXPLAIN`)

- Colunas usadas frequentemente em `WHERE`, `JOIN ON`, `ORDER BY` e chaves estrangeiras (em bancos que não indexam FK automaticamente, como Postgres) precisam de índice adequado.
- **Índices Compostos**: respeite a ordem das colunas — colunas de igualdade (`=`) primeiro, colunas de faixa (`>`, `<`, `BETWEEN`) ou `ORDER BY` depois.
- **Cuidado com funções na coluna**: `WHERE LOWER(email) = ...` ou `WHERE YEAR(created_at) = 2026` anula índices comuns; use índice funcional ou intervalo (`created_at >= ... AND created_at < ...`).
- Em produção com tráfego ativo, prefira criação sem bloqueio de escrita (`CREATE INDEX CONCURRENTLY` no Postgres).

## 3. Overfetching e Paginação

- Evite `SELECT *` em tabelas largas (com blobs, JSONB grandes ou textos longos) — projete apenas as colunas usadas.
- Em tabelas grandes, `OFFSET 100000` degrada linearmente; prefira **paginação por cursor (*keyset pagination*)** (`WHERE (created_at, id) < (:cursorDate, :cursorId) ORDER BY created_at DESC, id DESC LIMIT 20`).
