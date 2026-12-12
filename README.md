<img width="2089" height="281" alt="image" src="https://github.com/user-attachments/assets/915181fb-d041-4d1f-828f-0afed63eb01e" />

# skillEletrohits

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/Skills-16%20Faixas%20%7C%204%20Álbuns-blueviolet.svg)](#-catálogo-por-álbum)
[![Architecture](https://img.shields.io/badge/Arquitetura-3%20Camadas%20%7C%20Stack--Agnostic-10b981.svg)](#-arquitetura-em-3-camadas-progressive-disclosure)
[![Multi-IDE](https://img.shields.io/badge/Compatível-Antigravity%20%7C%20Android%20Studio%20%7C%20IntelliJ%20%7C%20Claude%20%7C%20Cursor-00ADD8.svg)](#-como-instalar-e-usar)

Coletânea aberta de **Agent Skills em camadas** (*Progressive Disclosure*, inspirada no padrão `agentskills.io` / Vercel) e organizada em **Álbuns temáticos** (*Summer Eletrohits*) para transformar seu assistente de IA em um time de *Staff Engineers*, *AppSec*, *SREs* e *Product Designers*.

**100% agnóstico de stack nos álbuns principais** (Java, Kotlin, TypeScript/JS, Python, Go, Web, Mobile) · **Compatível com:** Google Antigravity · Android Studio · IntelliJ IDEA · Claude Code · Cursor · Windsurf

---

## 🧩 Arquitetura em 3 Camadas (Progressive Disclosure)

Em vez de despejar instruções monolíticas de uma só vez no contexto do agente, cada skill do `skillEletrohits` carrega conhecimento sob demanda:

1. **Camada 1 — Descoberta (Frontmatter YAML)**: apenas `name` e `description` (~60 tokens) ficam no índice inicial.
2. **Camada 2 — Orquestrador (`SKILL.md` enxuto)**: carregado só quando a skill é ativada. Traz guardrails invioláveis, etapas macro e uma **Decision Tree** indicando o que ler.
3. **Camada 3 — Profundidade Sob Demanda (`references/`, `assets/`, `scripts/`)**: guias profundos por etapa ou tecnologia opcional (ex.: `baas-rls.md` só em projetos BaaS), templates de entrega e scripts read-only executados apenas quando o contexto exige.

---

## 📚 Catálogo por Álbum

<!-- AUTO_SKILLS_TABLE:START -->
### 💿 Vol. 1 — Segurança & Integridade

| Skill | Descrição | Camada 3 | Arquivo |
| :--- | :--- | :--- | :--- |
| 🪩 `codebase-audit` | Use esta skill para realizar uma auditoria técnica panorâmica e 100% somente-leitura (read-only) de qualquer aplicação (Web, API, Mobile ou Backend), gerando o relatório AUDITORIA.md com diagnóstico de testes, segurança, integridade transacional, performance e arquitetura. Não use para corrigir código diretamente ou auditar interface/UX (use ui-ux-audit). | `4 refs · 1 asset · 1 script` | [`SKILL.md`](skills/vol-1-security/codebase-audit/SKILL.md) |
| `input-validation-guard` | Use esta skill para blindar fronteiras de dados e contratos em runtime (Zod, Pydantic, Bean Validation, kotlinx.serialization, DTOs) tanto no Backend/APIs (Inbound, prevenindo mass assignment e payloads abusivos) quanto no consumo de APIs terceiras (Outbound, eliminando type casting cego). Não use para auditoria geral de permissões/segredos (use security-audit). | `3 refs` | [`SKILL.md`](skills/vol-1-security/input-validation-guard/SKILL.md) |
| `security-audit` | Use esta skill para auditar e corrigir vulnerabilidades de segurança em qualquer aplicação (Web, Mobile, API ou BaaS): regras de negócio expostas no cliente (Zero-Client Trust), vazamento de segredos, falhas de autorização/IDOR/RBAC e Row Level Security (RLS) em bancos expostos por API. Não use para validação de schemas/contratos (use input-validation-guard) nem concorrência/pagamentos (use transaction-integrity). | `4 refs · 1 asset` | [`SKILL.md`](skills/vol-1-security/security-audit/SKILL.md) |
| `transaction-integrity` | Use esta skill para auditar, prevenir e corrigir race conditions (estoque, saldo, cupons, vagas, convites, contadores) e garantir idempotência em endpoints críticos, chamadas de pagamento e webhooks (Stripe, Pagar.me, Asaas, Mercado Pago ou APIs transacionais). Não use para validação de schema/DTOs (use input-validation-guard) nem autorização/RLS (use security-audit). | `4 refs` | [`SKILL.md`](skills/vol-1-security/transaction-integrity/SKILL.md) |

### 🏗️ Vol. 2 — Arquitetura, Qualidade & Performance

| Skill | Descrição | Camada 3 | Arquivo |
| :--- | :--- | :--- | :--- |
| `integration-testing` | Use esta skill para cobrir fluxos críticos da aplicação (autenticação, checkout, webhooks, escrita de dados e permissões) com testes de integração realistas (estilo request specs), usando banco de teste real e mockando apenas serviços externos. Não use para testes de caracterização de refatoração isolada (use safe-refactoring). | `3 refs` | [`SKILL.md`](skills/vol-2-engineering/integration-testing/SKILL.md) |
| `performance-audit` | Use esta skill para diagnosticar e otimizar gargalos reais de performance em backend, banco de dados ou frontend (queries N+1, índices ausentes, waterfalls assíncronos, overfetching, caching, vazamento de memória e latência p95/p99). Não use para otimização prematura sem evidência ou refatoração puramente estrutural (use safe-refactoring). | `3 refs · 1 asset` | [`SKILL.md`](skills/vol-2-engineering/performance-audit/SKILL.md) |
| `resilience-observability` | Use esta skill para blindar aplicações para produção com observabilidade útil e tolerância a falhas: logs estruturados sem vazar PII/segredos, correlation IDs, timeouts/retries com backoff/circuit breaker em chamadas externas e tratamento consistente de erros. Não use para auditoria de segurança/AuthZ (use security-audit) nem idempotência de banco/pagamentos (use transaction-integrity). | `3 refs` | [`SKILL.md`](skills/vol-2-engineering/resilience-observability/SKILL.md) |
| `safe-refactoring` | Use esta skill para refatorar, modularizar ou dividir arquivos grandes, acoplados ou monolíticos ("God files", controllers, services ou telas gigantes) em camadas limpas, sem alterar o comportamento observável e protegido por testes de caracterização. Não use para corrigir bugs ou redesenhar features ao mesmo tempo. | `3 refs` | [`SKILL.md`](skills/vol-2-engineering/safe-refactoring/SKILL.md) |

### ✨ Vol. 3 — Interface, UX & Acabamento

| Skill | Descrição | Camada 3 | Arquivo |
| :--- | :--- | :--- | :--- |
| 🪩 `ui-ux-audit` | Use esta skill para realizar uma auditoria panorâmica e 100% somente-leitura (read-only) de interface, UX, acessibilidade, responsividade e microcopy de qualquer aplicação (Web, Mobile ou Desktop), gerando o relatório UX_AUDITORIA.md com recomendações priorizadas. Não use para auditoria de segurança/backend (use codebase-audit) nem para implementar telas diretamente (use premium-ux-craft ou design-system-craft). | `4 refs · 1 asset` | [`SKILL.md`](skills/vol-3-ux/ui-ux-audit/SKILL.md) |
| `a11y-interaction-guard` | Use esta skill para auditar e implementar acessibilidade real (WCAG AA) e ergonomia de interação em interfaces Web ou Mobile: navegação completa por teclado, foco visível e focus trap, semântica de formulários/ARIA, contraste mínimo e alvos de toque confortáveis. Não use para identidade visual/cores de marca (use design-system-craft) nem auditoria geral read-only (use ui-ux-audit). | `3 refs` | [`SKILL.md`](skills/vol-3-ux/a11y-interaction-guard/SKILL.md) |
| `design-system-craft` | Use esta skill para definir ou evoluir a direção visual, design tokens, tipografia, escala de espaçamento, superfícies light/dark, responsividade mobile-first e micro-interações/motion de qualquer interface (Web ou Mobile), eliminando aparência genérica ("AI slop"). Não use para fluxos de estados/recuperação de erro (use premium-ux-craft) nem auditoria WCAG/teclado (use a11y-interaction-guard). | `4 refs` | [`SKILL.md`](skills/vol-3-ux/design-system-craft/SKILL.md) |
| `premium-ux-craft` | Use esta skill ao projetar, codificar ou refinar fluxos de usuário e telas para elevar o produto acima do "teto de commodity": teatro do sistema (progresso em etapas), ações reversíveis (Undo/Optimistic UI), Matriz dos 5 Estados (Ideal, Empty, Loading, Error, Parcial), recuperação graciosa de falhas e microcopy humana em PT-BR. Não use para auditoria read-only (use ui-ux-audit) nem design system/tokens visuais puros (use design-system-craft). | `4 refs` | [`SKILL.md`](skills/vol-3-ux/premium-ux-craft/SKILL.md) |

### 🧭 Vol. 4 — Workflow, Decisões & Entrega

| Skill | Descrição | Camada 3 | Arquivo |
| :--- | :--- | :--- | :--- |
| `architecture-decision-record` | Use esta skill para tomar e documentar decisões técnicas importantes (escolha de stack, linguagem, banco de dados, arquitetura, mensageria, provedor cloud ou migração) com análise honesta de trade-offs, reversibilidade e geração de ADR/RFC enxuto. Não use para definir escopo de produto/MVP (use project-bootstrap-spec) nem criar issues no GitHub (use github-project-planner). | `2 refs · 1 asset` | [`SKILL.md`](skills/vol-4-workflow/architecture-decision-record/SKILL.md) |
| `github-project-planner` | Use esta skill como Tech Lead e Project Manager lean para estruturar projetos no GitHub: analisar issues/milestones existentes, fatiar entregas em Vertical Slices com Agent-Ready Specs em português (prontas para humanos ou agentes de IA) e automatizar criação/edição via gh CLI ou GitHub API. Não use para definir visão de MVP antes do backlog (use project-bootstrap-spec) nem revisar PRs (use pr-code-review). | `3 refs · 1 asset` | [`SKILL.md`](skills/vol-4-workflow/github-project-planner/SKILL.md) |
| `pr-code-review` | Use esta skill para revisar Pull Requests, diffs ou commits locais com rigor de Staff Engineer focado em risco real: corretude, segurança, concorrência, contratos quebrados, migrations perigosas, performance e testabilidade — sem nitpicks estéticos. Não use para auditoria inteira do repositório (use codebase-audit) nem refatoração ativa de arquivos (use safe-refactoring). | `2 refs · 1 asset` | [`SKILL.md`](skills/vol-4-workflow/pr-code-review/SKILL.md) |
| `project-bootstrap-spec` | Use esta skill ao iniciar um novo projeto de software do zero para definir escopo lean de MVP (o que entra e o que fica fora), fronteiras de domínio, estrutura inicial de diretórios e Definition of Done antes de escrever a primeira linha de código. Não use para comparar tecnologias/stacks em profundidade (use architecture-decision-record) nem criar issues no GitHub (use github-project-planner). | `2 refs · 1 asset` | [`SKILL.md`](skills/vol-4-workflow/project-bootstrap-spec/SKILL.md) |

<!-- AUTO_SKILLS_TABLE:END -->

> 💡 **Evolução por Stack (`stack-*`)**: os 4 álbuns numerados (`vol-1` a `vol-4`) são **agnósticos de linguagem/framework**. Skills específicas de uma única tecnologia podem ser adicionadas em **Edições Especiais** (`skills/stack-<tecnologia>/`), mantendo o núcleo limpo e instalável seletivamente.

---

## 🚀 Como Instalar e Usar

**1. Clone e sincronize:**
```bash
git clone https://github.com/euvitor/skillEletrohits.git ~/dev/skillEletrohits
cd ~/dev/skillEletrohits

# macOS / Linux (sincroniza todos os álbuns)
./sync.sh

# Windows (PowerShell)
.\sync.ps1
```

**2. Chame qualquer skill no chat da sua IDE:**
- *"Use a skill `codebase-audit` para fazer uma auditoria read-only deste projeto e gerar o `AUDITORIA.md`."*
- *"Aplique a skill `ui-ux-audit` nas telas principais e gere o `UX_AUDITORIA.md`."*
- *"Use `architecture-decision-record` para compararmos Postgres vs. DynamoDB para este serviço."*
- *"Aplique `transaction-integrity` no fluxo de baixa de estoque e checkout."*

<details>
<summary>⚙️ Filtrar por álbum (--album), opções por projeto, symlinks e estrutura</summary>

### Instalar apenas álbuns específicos (economia extra de contexto)
```bash
# macOS / Linux (suporta um ou vários álbuns separados por vírgula)
./sync.sh --album vol-1              # Apenas Segurança & Integridade
./sync.sh --album vol-1,vol-2        # Perfil Backend / Engenharia
./sync.sh --album vol-3,vol-4        # Perfil Produto / UX & Workflow

# Windows (PowerShell)
.\sync.ps1 -Album vol-1,vol-2
```

### Vincular apenas a um projeto específico
```bash
# macOS / Linux
./sync.sh --project /caminho/do/seu-projeto

# Windows (PowerShell)
.\sync.ps1 -Project "C:\caminho\do\seu-projeto"
```

### Atualizar skills existentes
```bash
cd ~/dev/skillEletrohits && git pull && ./sync.sh
```

### Destinos sincronizados no modo global (pastas completas com `references/`, `assets/` e `scripts/`)
- `~/.gemini/config/skills/` (Antigravity Global)
- `~/.android-studio/skills/` (Android Studio Global)
- `~/Library/Caches/JetBrains/*/aia/agents/` (IntelliJ IDEA / Extensão Oficial Antigravity & AI Assistant)
- `~/.agents/skills/` (Padrão Global Multi-IDE)
- `~/.junie/skills/` (JetBrains Junie)
- `~/.claude/skills/` (Claude Code)
- `~/.cursor/skills/` (Cursor — suporte nativo a Progressive Disclosure)

### Estrutura do repositório
```text
skillEletrohits/
├── AGENTS.md                     # Contrato permanente de arquitetura em camadas
├── LICENSE                       # Licença MIT
├── plugin.json                   # Manifesto compatível com Antigravity (v3.0.0)
├── sync.sh                       # Sincronizador automático (macOS / Linux)
├── sync.ps1                      # Sincronizador automático (Windows PowerShell)
├── scripts/
│   ├── update-catalog.py         # Gerador automático do catálogo e badge no README
│   └── validate-skills.py        # Validador de CI (frontmatter, camadas, links e órfãos)
├── .github/workflows/
│   ├── update-skills-catalog.yml # Atualiza README após merge na main
│   └── validate-skills.yml       # Valida PRs automaticamente
├── README.md
└── skills/
    ├── vol-1-security/           # Vol. 1 — Segurança & Integridade
    ├── vol-2-engineering/        # Vol. 2 — Arquitetura, Qualidade & Performance
    ├── vol-3-ux/                 # Vol. 3 — Interface, UX & Acabamento
    └── vol-4-workflow/           # Vol. 4 — Workflow, Decisões & Entrega
```

</details>

---

## 🤝 Como Contribuir

1. Leia o contrato de arquitetura em [AGENTS.md](AGENTS.md);
2. Faça um **Fork** e crie sua branch (`git checkout -b feature/minha-skill`);
3. Adicione `skills/<album>/<nome-da-skill>/SKILL.md` (<= 140 linhas, com `references/` e `assets/` em 1 nível de profundidade);
4. Valide localmente com `python3 scripts/validate-skills.py` e `python3 scripts/update-catalog.py`;
5. Envie um **Pull Request** — nosso CI valida frontmatter, orçamento de linhas, integridade de links relativos e unicidade automaticamente.
