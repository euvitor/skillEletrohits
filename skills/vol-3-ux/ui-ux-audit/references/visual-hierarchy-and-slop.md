# Etapa 1 — Hierarquia Visual, Consistência e Sinais de "AI Slop"

Inspecione estilos, tokens, layouts e componentes principais buscando falhas estruturais de acabamento:

## 1. Sinais de Interface Genérica ("AI Slop")
- Paleta genérica sem identidade (ex.: gradientes roxo/azul padronizados sem intenção de marca).
- Todos os cards com exatamente o mesmo peso visual, borda, sombra e tamanho — nenhum ponto focal claro.
- Uso excessivo de ícones/emojis decorativos, badges redundantes ou "dashboards de KPIs falsos" sem hierarquia.
- Valores mágicos espalhados (`#3b82f6`, `13px`, `padding: 19px`) em vez de tokens consistentes de cor, tipografia e espaçamento.

## 2. Hierarquia Tipográfica e Ritmo Espacial
- Fica imediatamente óbvio em 3 segundos qual é a informação principal e qual é a ação primária da tela?
- Existe contraste suficiente de tamanho/peso entre título, subtítulo, corpo e metadados?
- Espaçamentos agrupam itens relacionados (Lei da Proximidade) e dão respiro suficiente para leitura?

## 3. Superfícies e Modos Light/Dark
- Se o app suporta dark mode, há cores hardcoded (`bg-white`, `text-black`) quebrando contraste?
- A elevação de camadas (fundo → card → popover/modal) é perceptível e consistente?
