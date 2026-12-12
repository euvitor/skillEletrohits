# Relatório de Auditoria de Segurança (AppSec)

## Resumo de Riscos

| Risco | Vulnerabilidade / Achado | Arquivo e Linha | Impacto Potencial | Correção Proposta |
| :---: | :--- | :--- | :--- | :--- |
| **CRÍTICO** | [Ex.: Exposição de chave administrativa no client] | `caminho/arquivo:linha` | [Impacto prático] | [Ação + rotação de chave] |
| **ALTO** | [Ex.: IDOR em atualização de recurso sem filtro de dono] | `caminho/arquivo:linha` | [Impacto prático] | [Filtrar por usuário/tenant autenticado] |
| **MÉDIO** | [Ex.: Policy/permissão permissiva] | `caminho/arquivo:linha` | [Impacto prático] | [Aplicar mínimo privilégio] |

## Alertas de Ação Imediata (Fora do Código)

- [ ] **Rotação de Credenciais**: listar quaisquer chaves/tokens que precisem ser revogados e regenerados imediatamente.
- [ ] **Migrations / Policies**: listar alterações de banco que aguardam revisão humana antes de execução.

## Plano de Correção Incremental

1. [Correção #1 — maior severidade]
2. [Correção #2]
3. [Verificação via testes de acesso indevido — recomendar `integration-testing` se não houver cobertura]
