# Superfícies, Elevação e Temas Light / Dark

## 1. Elevação por Luminância e Bordas Sutis

- **Light Mode**: canvas ligeiramente suavizado (off-white), cards em superfície clara com borda sutil (`1px`) e sombra muito leve apenas em elementos flutuantes (menus, modais, toasts).
- **Dark Mode**: evite preto puro `#000000` como fundo geral de texto longo (prefira grafite profundo com leve matiz). No dark mode, **sombras quase somem** — construa profundidade deixando superfícies mais elevadas **levemente mais claras** que o fundo + borda hairline sutil (`rgba(255,255,255,0.08)`).

## 2. Regras de Ouro para Dark Mode Sem Quebras

- Nunca use cores hardcoded (`white`, `#000`, `bg-gray-100`) fora de tokens semânticos.
- Reduza levemente a saturação de cores vibrantes (vermelho, azul, verde) no dark mode para não causar vibração óptica sobre fundos escuros.
- Evite texto branco puro `#FFFFFF` em parágrafos longos no dark mode — prefira ~88–92% de opacidade/luminância para texto primário e ~65% para secundário, mantendo contraste >= 4.5:1.
- Adapte imagens, ilustrações e logos transparentes para não desaparecerem sobre fundo escuro.
