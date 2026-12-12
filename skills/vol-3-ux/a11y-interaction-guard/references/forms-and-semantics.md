# Formulários Acessíveis, Semântica e Regiões Dinâmicas

## 1. Formulários Sem Ambiguidade

- **Todo campo precisa de `<label>` visível e associado** (`htmlFor`/`id` ou `contentDescription`/`label` nativo). `placeholder` **não** substitui label (some quando o usuário começa a digitar e costuma ter baixo contraste).
- Associe textos de ajuda e mensagens de erro ao campo via `aria-describedby` e marque campos inválidos com `aria-invalid="true"`.
- Defina atributos de `autocomplete` (`email`, `name`, `current-password`, `postal-code`) e `inputMode` (`numeric`, `decimal`, `tel`) para teclados móveis corretos.
- Botões somente com ícone (ex.: fechar `X`, editar lápis, menu hambúrguer) **devem** ter nome acessível (`aria-label="Fechar modal"` / `contentDescription`).

## 2. Landmarks e Estrutura de Títulos

- Use landmarks semânticos (`<header>`, `<nav>`, `<main>`, `<footer>`) e hierarquia ordenada de títulos (`h1` único principal → `h2` → `h3`, sem pular níveis apenas por estilo visual).
- Imagens informativas exigem `alt` conciso descrevendo o significado; imagens puramente decorativas devem ter `alt=""` (ou `aria-hidden="true"` em ícones decorativos).

## 3. Anúncio de Mudanças Assíncronas (`aria-live`)

- Toasts de sucesso, resultados de busca filtrados e banners de progresso devem usar `role="status"` / `aria-live="polite"`.
- Erros críticos de submissão ou alertas urgentes devem usar `role="alert"` / `aria-live="assertive"`.
