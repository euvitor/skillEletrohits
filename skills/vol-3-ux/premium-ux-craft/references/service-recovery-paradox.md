# Recuperação de Serviço (O Paradoxo da Falha)

> **O Paradoxo da Recuperação de Serviço**: quando um produto falha, mas acolhe o usuário, preserva o trabalho dele e resolve o problema com agilidade e clareza (como o clássico *T-Rex do Chrome* quando a internet cai), a confiança do usuário torna-se **maior** do que se o erro nunca tivesse acontecido.

## Regras Práticas de Recuperação

1. **Preservação Inviolável de Dados Digitados**:
   - Nunca resete formulários quando uma requisição falhar.
   - Em rascunhos longos (artigos, cadastros multi-etapas), persista rascunho local automático (*autosave*) para sobreviver a fechamento acidental de aba ou queda de conexão.
2. **Retry com 1 Clique no Local do Erro**:
   - Ofereça um botão **"Tentar novamente"** que reexecuta exatamente a ação que falhou sem forçar o usuário a recarregar a página inteira ou preencher tudo de novo.
   - Em falhas de rede transitórias, revalide automaticamente ao reconectar (`online` event / foco de tela).
3. **Validação Construtiva e Foco Automático**:
   - Ao falhar a validação de um formulário, mova o foco/scroll suavemente para o primeiro campo com erro e exiba a instrução logo abaixo dele.
4. **Humanidade e Deleite sob Estresse**:
   - Em páginas `404`, quedas de conexão ou limites atingidos, use tom honesto e leve com atalhos reais para o usuário continuar sua tarefa (voltar ao início, buscar, retomar rascunho).
