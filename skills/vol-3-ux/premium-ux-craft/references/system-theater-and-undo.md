# Teatro do Sistema, Reversibilidade e Micro-Feedbacks

## 1. O Teatro do Sistema (Progressive Stepper Feedback)

- **Erro comum**: exibir um spinner genérico mudo enquanto executa uma operação demorada (> 1s, como chamada de IA, checkout, importação ou geração de relatório).
- **Padrão premium**: decomponha a espera em **etapas visíveis** com micro-mensagens que dão transparência ao trabalho em andamento:
  - *"Validando dados..."* → *"Consultando operadora..."* → *"Gerando recibo..."*
- Reduz a ansiedade percebida e aumenta a confiança e o valor percebido do produto.

## 2. Reversibilidade em Vez de Punição (`Undo` > Modais Destrutivos)

- **Erro comum**: disparar um modal punitivo (*"Tem certeza que deseja excluir?"*) em toda ação reversível, gerando fadiga de clique.
- **Padrão premium (Optimistic UI + Undo Toast)**:
  1. Remova/arquive o item imediatamente na interface com transição suave;
  2. Exiba uma barra temporizada (*Toast* de 5–7s) com botão **"Desfazer"** (*Undo*);
  3. Efetive a exclusão definitiva após o timer expirar ou suporte reversão via soft-delete no backend.
- Reserve modais de confirmação explícita **apenas** para ações verdadeiramente irreversíveis e de alto impacto (ex.: excluir conta, apagar banco/organização inteira).

## 3. Feedback Imediato em Todo Controle

- Todo elemento interativo deve responder visualmente em < 100ms: estados de `hover`, `active`/press, `focus-visible`, `disabled` e `loading` interno no próprio botão (preservando sua largura para não deslocar o layout).
