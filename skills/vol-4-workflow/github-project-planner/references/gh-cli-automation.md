# Automação via `gh` CLI e GitHub API

Execute somente **após a aprovação explícita do usuário** no chat.

## 1. Inspeção Prévia (Passo 1)
```bash
# Listar milestones abertos
gh api repos/:owner/:repo/milestones --jq '.[] | "#\(.number) \(.title) (\(.state))"'

# Listar issues existentes
gh issue list --state all --limit 30

# Verificar labels disponíveis no repositório
gh label list --limit 50
```

## 2. Garantir Labels Necessárias (Idempotente)
Crie apenas labels que ainda não existam no repo (use `--force` para evitar erro se já existir):
```bash
gh label create "p0-critical" --color "B60205" --description "Bloqueador imediato do caminho crítico" --force
gh label create "p1-core" --color "D93F0B" --description "Essencial para o milestone atual" --force
gh label create "p2-polish" --color "FBCA04" --description "Acabamento e melhoria secundária" --force
```

## 3. Criar Milestone e Issues Vinculadas
```bash
# Criar Milestone e capturar título/número
MILESTONE_TITLE="v0.1.0 - MVP Funcional"
gh api repos/:owner/:repo/milestones \
  -f title="$MILESTONE_TITLE" \
  -f description="Jornada vital de ponta a ponta com testes reais"

# Criar Issue (use heredoc para preservar Markdown limpo)
gh issue create \
  --title "feat(pedidos): implementar criação atômica de pedido com baixa de estoque" \
  --milestone "$MILESTONE_TITLE" \
  --label "enhancement,backend,p0-critical" \
  --body-file - <<'EOF'
...corpo seguindo assets/issue-template.md...
EOF
```

## 4. Atualizar Issue Existente (sem duplicar)
```bash
gh issue edit <NUMERO> --milestone "$MILESTONE_TITLE" --add-label "p0-critical"
```

Se ferramentas MCP do GitHub estiverem disponíveis e autenticadas, você pode usá-las de forma equivalente ao `gh` CLI.
