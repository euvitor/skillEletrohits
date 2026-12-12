# Formato Padrão de Parecer de Code Review

## Veredito
- **Decisão**: ✅ Aprovar | 🟡 Aprovar com Ressalvas | 🔴 Solicitar Mudanças
- **Resumo do PR (2 linhas)**: [O que muda e qual o nível de risco / blast radius]

## Pontos Encontrados

### 🔴 Bloqueantes (Precisam ser corrigidos antes do merge)
- **`arquivo:linha`** — **[Título curto]**:
  - **Risco**: [Impacto concreto em produção/segurança/corretude]
  - **Sugestão**: [Correção direta ou trecho de exemplo]

### 🟡 Importantes (Recomendado corrigir neste PR ou abrir issue imediata)
- **`arquivo:linha`** — **[Título curto]**: [Explicação objetiva + sugestão]

### 💡 Sugestões (Opcional — não bloqueia merge)
- **`arquivo:linha`** — [Melhoria pontual de clareza ou ergonomia]

## Pontos Positivos
- [1 ou 2 escolhas bem feitas pelo autor que vale reforçar]
