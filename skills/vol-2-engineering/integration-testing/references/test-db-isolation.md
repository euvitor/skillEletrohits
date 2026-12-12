# Isolamento de Banco de Dados e Ambiente de Testes

## 1. Framework Idiomático

Use o runner já configurado no projeto (`Vitest`, `Jest`, `Pytest`, `JUnit 5`, `go test`, `RSpec`, etc.). Só proponha instalar uma nova ferramenta se o projeto não tiver nenhuma — com aprovação explícita do usuário.

## 2. Banco de Dados de Teste Real e Isolado

Escolha a opção mais idiomática para a stack:
- **Containers descartáveis**: Testcontainers (Java, Go, Node, Python) ou `docker-compose.test.yml` apontando para uma porta dedicada.
- **BaaS local**: CLI local (ex.: `supabase start`) quando o projeto depender de RLS/Auth integrados.
- **Schema/Database dedicado**: banco exclusivo `*_test` com guard explícito no setup falhando imediatamente se a URL não parecer ambiente de teste.

## 3. Higiene Entre Testes (Zero Flakiness)

Garanta que cada teste comece em estado limpo e previsível:
- **Preferência 1**: transação por teste com `ROLLBACK` automático (mais rápido, quando a arquitetura permitir).
- **Preferência 2**: `TRUNCATE ... RESTART IDENTITY CASCADE` (ou limpeza dirigida das tabelas afetadas) em `beforeEach`/`afterEach`.
- Execute as **migrations reais** no banco de teste antes da suíte — nunca crie um schema paralelo "simplificado" diferente da produção.
