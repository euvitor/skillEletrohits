# Etapa 2 — Cobertura dos 5 Estados e Recuperação de Falhas

Para cada tela/componente crítico mapeado, verifique se todos os estados existem no código:

| Estado | O que auditar |
| :--- | :--- |
| **1. Ideal** | Suporta textos muito longos, números grandes e nomes quebrados sem estourar o layout? |
| **2. Empty (Vazio)** | Em vez de tabela vazia ou `"Sem dados"`, acolhe o usuário e oferece CTA claro para o primeiro passo? |
| **3. Loading** | Usa Skeletons proporcionais (zero CLS) ou progresso em etapas (*Teatro do Sistema*) em vez de spinner genérico travando a tela? |
| **4. Error** | Exibe causa compreensível + botão de **Tentar novamente** no local, sem tela branca nem erro técnico cru (`500`, `undefined`)? |
| **5. Parcial / Offline** | Se parte da tela falhar ou cair a conexão, preserva o restante ou mostra dados em cache com aviso discreto? |

## Preservação de Trabalho e Reversibilidade
- Em formulários, se o envio falhar, **os dados digitados pelo usuário permanecem intactos**?
- Ações destrutivas comuns usam *Undo Toast* reversível ou interrompem o fluxo com modais repetitivos?
- Botões submetendo operações assíncronas exibem estado `loading`/`disabled` para evitar duplo clique?
