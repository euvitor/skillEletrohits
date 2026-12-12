# Tokens Semânticos, Tipografia e Escala Espacial

## 1. Tokens em Dois Níveis (Primitivos → Semânticos)

Separe a paleta bruta do papel que a cor desempenha na interface:
- **Primitivos**: `--neutral-50` .. `--neutral-950`, `--brand-500`, `--danger-600`.
- **Semânticos** (usados nos componentes):
  - `--bg-canvas`, `--bg-surface`, `--bg-elevated`
  - `--text-primary`, `--text-secondary`, `--text-muted`
  - `--border-subtle`, `--border-strong`
  - `--accent-bg`, `--accent-fg`
  - `--status-success`, `--status-warning`, `--status-danger`

## 2. Tipografia com Intenção

- Combine no máximo **2 famílias** (ex.: display/sans geométrica ou humanista + monospace para números/código).
- Use `tabular-nums` (`font-variant-numeric: tabular-nums`) em **tabelas, preços, contadores e timers** para evitar que números "tremam" ao mudar.
- Defina escala clara (ex.: `12 / 14 / 16 / 20 / 24 / 32`) com `line-height` generoso em corpo de texto (`1.5–1.6`) e mais fechado em títulos (`1.15–1.25`).
- Limite largura de parágrafos longos a **60–75 caracteres** (`max-w-prose`) para conforto de leitura.

## 3. Ritmo Espacial (Base 4px / 8px)

- Use uma escala consistente (`4, 8, 12, 16, 24, 32, 48, 64`).
- **Lei da Proximidade**: o espaço **entre** grupos distintos deve ser visivelmente maior (ex.: `24px–32px`) do que o espaço **dentro** de um grupo (ex.: `8px–12px`).
- Alinhe raios de borda aninhados: `raio_externo = raio_interno + padding` para evitar curvas visualmente desalinhadas.
