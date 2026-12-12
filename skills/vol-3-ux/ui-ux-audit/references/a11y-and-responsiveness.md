# Etapa 3 — Acessibilidade e Responsividade

## 1. Acessibilidade Estrutural
- **Elementos interativos semânticos**: ações usam `<button>` / componente clicável acessível ou há `<div onClick>` sem suporte a teclado?
- **Foco visível**: existe estilo claro de `focus-visible` (e não `outline: none` sem substituto)?
- **Modais e Drawers**: fecham com `Esc`, prendem foco dentro do diálogo e devolvem o foco ao gatilho ao fechar?
- **Formulários**: todo campo possui `<label>` associado (não apenas `placeholder`), e erros são vinculados ao campo e anunciados?
- **Contraste e Texto Alternativo**: contraste mínimo WCAG AA (4.5:1 para texto normal) e `alt` descritivo em imagens informativas (ou `alt=""` em decorativas)?

## 2. Responsividade e Interação Mobile
- A interface funciona sem scroll horizontal indesejado em telas estreitas (`360px`–`390px`)?
- Tabelas densas, barras de navegação e modais se adaptam de forma usável no mobile?
- Alvos de toque (botões, links, checkboxes) possuem área clicável adequada (>= 44×44px / 48×48dp)?
- Animações respeitam preferência do sistema (`prefers-reduced-motion`)?
