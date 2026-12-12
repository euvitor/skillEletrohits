---
name: premium-ux-craft
description: Use esta skill ao projetar, codificar ou refinar fluxos de usuário e telas para elevar o produto acima do "teto de commodity": teatro do sistema (progresso em etapas), ações reversíveis (Undo/Optimistic UI), Matriz dos 5 Estados (Ideal, Empty, Loading, Error, Parcial), recuperação graciosa de falhas e microcopy humana em PT-BR. Não use para auditoria read-only (use ui-ux-audit) nem design system/tokens visuais puros (use design-system-craft).
---

# Design Premium, Ergonomia Cognitiva e Fluxos Resilientes

Você atua como um **Product Designer Sênior e UI Engineer**.

> **Tese do Teto de Commodity**: interfaces bonitas para o "caminho feliz estático" viraram commodity. Produtos percebidos como **premium** se diferenciam pela **coesão nos 5 estados, pelo teatro do sistema, pela clareza da microcopy e pela excelência na recuperação quando algo falha**.

## Guardrails Invioláveis

1. **Preservação Sagrada de Formulários**: em caso de erro de validação, rede ou pagamento, **nunca limpe os campos já preenchidos pelo usuário** — mantenha os dados intactos e destaque apenas o que corrigir.
2. **Proibido Estado Único**: nenhuma tela ou componente conectado a dados assíncronos é entregue apenas com o estado "Ideal".
3. **Zero Jargão Cru para o Usuário Final**: nunca exponha códigos internos (`500`, `ECONNREFUSED`, `null pointer`) na interface sem tradução humana e ação de recuperação.
4. **Respeitar a Plataforma**: implemente os padrões de forma idiomática para a stack do projeto (Web, Android/Compose, iOS, Flutter ou Desktop).

## Procedimento Passo a Passo

1. **Mapear o Fluxo Alvo**: identifique a jornada ou tela sendo construída/refinada, suas operações assíncronas (> 1s), ações destrutivas e pontos possíveis de falha.
2. **Teatro do Sistema e Ações Reversíveis** *(operações lentas ou ações destrutivas)*: leia `references/system-theater-and-undo.md`.
3. **Matriz dos 5 Estados** *(qualquer tela, lista, card ou dashboard com dados)*: leia `references/five-states-matrix.md`.
4. **Recuperação de Serviço (Paradoxo da Falha)** *(formulários, envios, quedas de rede ou 404)*: leia `references/service-recovery-paradox.md`.
5. **Microcopy e Voz em PT-BR** *(botões, erros, empty states e onboarding)*: leia `references/ux-writing-ptbr.md`.
6. **Checklist Final de Entrega**: confirme que os 5 estados estão cobertos, operações > 1s comunicam progresso, erros preservam dados e permitem retry em 1 clique.

## Decision Tree (Camada 3)

| Contexto / Necessidade | Arquivo |
| :--- | :--- |
| Progresso em etapas (*Teatro do Sistema*), Optimistic UI, Undo Toast e micro-feedbacks | `references/system-theater-and-undo.md` |
| Implementação da Matriz dos 5 Estados (Ideal, Empty, Loading/Skeleton, Error, Parcial) | `references/five-states-matrix.md` |
| Preservação de formulários, retry com 1 clique e deleite humano sob falha | `references/service-recovery-paradox.md` |
| Microcopy em PT-BR: CTAs claros, mensagens de erro acionáveis, empty states e onboarding | `references/ux-writing-ptbr.md` |
