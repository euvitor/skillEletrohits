---
description: Regras permanentes de arquitetura em camadas (Progressive Disclosure), independência de stack e governança de álbuns do repositório skillEletrohits.
---

# skillEletrohits — Contrato de Arquitetura de Skills

Ao criar, editar ou revisar skills neste repositório, siga rigorosamente estas invariantes:

## 1. Progressive Disclosure em 3 Camadas

- **Camada 1 (Frontmatter YAML)**:
  - `name` em formato slug (`a-z`, `0-9`, `-`), idêntico ao nome da pasta da skill.
  - `description` em 3ª pessoa (PT-BR, 10–1024 caracteres) com gatilhos claros de *quando usar* e, quando houver sobreposição possível, *quando não usar*.
- **Camada 2 (`SKILL.md`)**:
  - Manter enxuto (**meta <= 140 linhas**, **teto duro no CI: 200 linhas**).
  - Deve conter apenas: papel/princípio central, guardrails invioláveis, fluxo macro em etapas e uma tabela **Decision Tree** apontando para os arquivos da Camada 3.
  - Proibido colar templates extensos ou blocos longos de código diretamente no `SKILL.md`.
- **Camada 3 (`references/`, `assets/`, `scripts/`, `rules/`)**:
  - `references/*.md`: procedimentos profundos, checklists técnicos, exemplos multi-stack e anexos condicionais por tecnologia.
  - `assets/*.md`: templates de saída (relatórios, ADRs, issues, briefs).
  - `scripts/*`: helpers executáveis opcionais (somente biblioteca padrão, sem dependências externas, preferencialmente read-only).
  - **Profundidade máxima: 1 nível** — proibido criar subpastas dentro de `references/`, `assets/`, `scripts/` ou `rules/`.
  - **Zero links quebrados e zero arquivos órfãos**: todo arquivo da Camada 3 deve ser explicitamente referenciado no `SKILL.md` por caminho relativo (ex: `references/arquivo.md`), e todo caminho relativo citado deve existir.

## 2. Governança de Álbuns e Independência de Stack

- Álbuns numerados (`skills/vol-N-<tema>/`) são **100% agnósticos de stack**. Nunca acople o `SKILL.md` principal a uma única linguagem, framework ou fornecedor.
- Orientações específicas de uma stack popular dentro de uma skill universal devem viver em um arquivo condicional em `references/` (ex: `references/baas-rls.md`), carregado somente quando o projeto usar aquela tecnologia.
- Skills inteiramente acopladas a uma tecnologia específica pertencem a discos especiais `skills/stack-<tecnologia>/`, criados apenas sob demanda (nunca manter álbuns vazios).
- Prefira **skills âncora** (3 a 4 por álbum) usando camadas em vez de fragmentar subtemas em dezenas de micro-skills.

## 3. Validação Obrigatória Antes de Concluir

Sempre execute após alterar qualquer skill, álbum ou script:

```bash
python3 scripts/validate-skills.py
python3 scripts/update-catalog.py
```
