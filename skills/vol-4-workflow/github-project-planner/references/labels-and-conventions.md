# Convenções de Labels e Anti-Padrões

## Combinação Padrão de Labels (Tipo + Prioridade + Camada)

### 1. Tipo (Conventional Commits)
- `enhancement`: nova funcionalidade ou recurso.
- `bug`: correção de defeito ou comportamento inesperado.
- `refactor`: melhoria estrutural sem alterar comportamento.
- `security`: vulnerabilidade, controle de acesso, RLS, validação ou segredos.
- `documentation`: ADRs, contratos de API e guias técnicos.

### 2. Prioridade (Caminho Crítico)
- `p0-critical`: bloqueador imediato — nada crítico avança sem isso.
- `p1-core`: essencial para entregar a meta do milestone atual.
- `p2-polish`: acabamento, micro-interação ou melhoria secundária.

### 3. Camada Técnica
- `frontend`, `backend`, `database`, `mobile`, `devops`.

## Anti-Padrões Proibidos
- ❌ **Issues genéricas**: *"Refatorar backend"* ou *"Melhorar UX"* — sempre especifique o módulo, o comportamento esperado e o critério de pronto.
- ❌ **Despejar 20 issues de uma vez**: mantenha o backlog vivo e enxuto; foque no milestone atual.
- ❌ **Pedir cópia manual**: sempre ofereça e execute a criação direta via `gh` CLI ou GitHub API/MCP após aprovação.
