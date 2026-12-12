# Contraste WCAG AA, Tipografia Escalável e Alvos de Toque

## 1. Padrões Mínimos de Contraste (WCAG 2.1 AA)

| Elemento | Contraste Mínimo |
| :--- | :---: |
| Texto normal (< 18px regular ou < 14px bold) | **4.5 : 1** |
| Texto grande (>= 18px regular ou >= 14px bold) | **3.0 : 1** |
| Bordas de inputs, ícones funcionais, gráficos e indicadores de foco | **3.0 : 1** |

- Verifique contraste em **todos os estados** (`default`, `hover`, `active`, `focus`) e em ambos os temas (Light e Dark).
- Nunca dependa apenas de cor (vermelho vs. verde) para indicar erro, sucesso ou séries de gráfico — adicione ícone ou rótulo textual.

## 2. Zoom e Escalabilidade Tipográfica

- Use unidades relativas (`rem`/`em` na Web; `sp` no Android; Dynamic Type no iOS) para respeitar o tamanho de fonte configurado pelo usuário.
- A interface deve permanecer legível e sem corte de texto em **200% de zoom** (nunca bloqueie zoom com `user-scalable=no` / `maximum-scale=1`).

## 3. Alvos de Toque (Touch Targets) e Ponteiro

- Todo botão, link isolado, checkbox ou item clicável deve ter área interativa mínima de **44×44px** (WCAG/iOS) ou **48×48dp** (Android/Material), mesmo que o ícone visual seja menor (expanda via padding ou área de hit).
- Mantenha espaçamento mínimo de **8px** entre alvos adjacentes críticos (ex.: *"Salvar"* vs. *"Excluir"*) para evitar toques acidentais.
