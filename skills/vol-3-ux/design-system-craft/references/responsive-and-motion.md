# Responsividade Real e Motion Funcional

## 1. Mobile-First e Layouts Fluidos

- Projete primeiro para a tela estreita (`360px–390px`), garantindo **zero overflow horizontal** e leitura confortável sem zoom.
- Adapte componentes densos conscientemente em telas menores:
  - **Tabelas** → cards empilhados ou tabela com coluna principal fixa e scroll horizontal explícito;
  - **Modais** → *bottom sheets* ou telas full-height no mobile;
  - **Sidebars** → *drawer* ou navegação inferior concisa.
- Prefira grids fluidos (`auto-fit` / `minmax`, flexbox com wrap, tamanhos relativos) em vez de larguras fixas quebradiças.

## 2. Motion com Propósito (Nunca Decorativo)

Animação só existe para **orientar espacialmente, confirmar ação ou suavizar mudança de estado**:
- **Durações rápidas e responsivas**:
  - Micro-feedbacks (hover, toggle, clique): `100ms–150ms`;
  - Transições de componentes (modal, dropdown, drawer, accordion): `180ms–260ms`;
  - Evite animações lentas (> 350ms) em fluxos repetitivos do dia a dia.
- **Curvas naturais**: prefira curvas desaceleradas (`ease-out` para entradas, `ease-in` rápido para saídas) em vez de `linear`.
- **Performance (60fps)**: anime apenas `transform` e `opacity` (evite animar `width`, `height`, `top`, `left` que causam reflow/CLS).
- **Respeito obrigatório ao usuário**: implemente fallback imediato via `@media (prefers-reduced-motion: reduce)` (ou equivalente nativo no Android/iOS) reduzindo deslocamentos para fade simples ou transição instantânea.
