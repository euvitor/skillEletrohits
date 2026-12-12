# Contratos Públicos, Compatibilidade e Migrations Seguras

> Carregue este guia sempre que o PR alterar **migrations de banco, endpoints/DTOs públicos, eventos/filas, variáveis de ambiente ou flags**.

## 1. Migrations de Banco em Produção (Zero-Downtime)

Durante um deploy rolling/blue-green, a **versão antiga do código roda junto com o schema novo** por alguns minutos:
- ❌ **Perigoso em 1 passo**: `DROP COLUMN`, `RENAME COLUMN`, `ALTER COLUMN TYPE` destrutivo ou `ADD COLUMN ... NOT NULL` sem `DEFAULT` (quebra instâncias antigas ou trava a tabela inteira).
- ✅ **Seguro (Expand & Contract)**:
  1. PR 1: adicionar coluna opcional/nova ou índice sem lock (`CREATE INDEX CONCURRENTLY`);
  2. PR 2: migrar código e backfill em lotes;
  3. PR 3: só então remover a coluna antiga.
- Verifique se a migration tem plano claro de rollback ou é reversível sem perda de dados.

## 2. Compatibilidade de APIs, Eventos e Contratos

- Remoção ou renomeação de campo JSON em resposta pública quebra clientes mobile/web antigos em cache?
- Novos campos obrigatórios em payloads de entrada têm default ou versionamento?
- Alterações em payloads de filas/eventos toleram mensagens antigas ainda em trânsito?

## 3. Variáveis de Ambiente e Configuração

- Toda nova variável de ambiente foi adicionada ao `.env.example` / docs de deploy com validação rápida no startup (*fail fast*) se estiver ausente?
