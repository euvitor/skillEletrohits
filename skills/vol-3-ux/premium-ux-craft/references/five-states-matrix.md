# Coesão em Escala: A Matriz dos 5 Estados

Toda tela, tabela, lista ou painel conectado a dados deve cobrir explicitamente os 5 estados abaixo:

| Estado | Padrão Commodity (Evitar) | Padrão Premium (Implementar) |
| :--- | :--- | :--- |
| **1. Ideal** | Só funciona com textos curtos de mockup | Hierarquia clara, suporte a textos longos (`truncate` / quebra limpa), números altos e listas grandes sem quebrar o layout. |
| **2. Empty (Vazio)** | Tela em branco ou texto seco `"Nenhum item"` | Ícone/ilustração contextual + explicação curta do valor da tela + **CTA primário** conduzindo ao primeiro passo (ex.: *"Você ainda não cadastrou nenhum cliente. [Cadastrar primeiro cliente]"*). |
| **3. Loading** | Spinner centralizado causando salto visual | **Skeleton Screens** espelhando a volumetria, altura e proporção do conteúdo real (CLS zero). |
| **4. Error** | `"Erro 500"` ou banner vermelho vago | Explicação humana do problema + botão **"Tentar novamente"** no contexto do componente + rota alternativa/suporte quando persistir. |
| **5. Parcial / Offline** | Quebra a página inteira por falha de 1 bloco | Degradação isolada por seção (*error boundary* local) ou exibição do último dado em cache com selo discreto (*"Modo offline · sincronizado há 5 min"*). |
