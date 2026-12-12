# Teclado, Foco Visível e Gestão de Diálogos

## 1. Semântica de Ações vs. Navegação

- **Navega para outra URL/rota** → link (`<a href="...">`).
- **Executa ação na tela** (abrir modal, salvar, alternar estado, excluir) → botão (`<button type="button">` ou `<button type="submit">`).
- Nunca use `<div onClick>` ou `<span onClick>` sem papel, `tabIndex` e handlers de `Enter`/`Space` — e mesmo assim, só se um `<button>` nativo for impossível.

## 2. Foco Visível e Ordem Lógica

- Garanta anel de foco nítido usando `:focus-visible` com contraste >= 3:1 contra o fundo adjacente (ex.: `2px solid` com `outline-offset: 2px`).
- A ordem de `Tab` deve seguir o fluxo visual de leitura (esquerda → direita, cima → baixo). Evite `tabIndex > 0`.
- Em páginas com navegação extensa, inclua link **"Pular para o conteúdo principal"** (*skip link*) visível ao receber foco.

## 3. Modais, Drawers e Popovers

Todo overlay modal deve cumprir 4 regras:
1. Ao abrir, mover o foco para dentro do diálogo (título ou primeiro campo interativo);
2. Prender o foco dentro do diálogo (*focus trap*) enquanto aberto (ou usar `<dialog>` / `inert` no fundo);
3. Fechar ao pressionar `Escape`;
4. Ao fechar, **devolver o foco ao botão que abriu o diálogo**.
