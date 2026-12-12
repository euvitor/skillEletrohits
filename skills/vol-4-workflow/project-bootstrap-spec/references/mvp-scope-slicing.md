# Fatiamento de MVP e Não-Objetivos (YAGNI)

## 1. Teste da Jornada Vital Única

Todo MVP precisa provar **1 jornada principal de ponta a ponta** que gera valor real para o usuário:
- Descreva a jornada em no máximo 5 passos (*Ex.: Usuário cria conta → Cadastra primeira despesa → Visualiza saldo consolidado do mês*).
- Qualquer feature que não seja estritamente necessária para essa jornada funcionar vai para a lista **"Fora da v0.1 (Não-Objetivos)"**.

## 2. Classificação de Escopo (3 Baldes)

1. **Essencial (v0.1 — Sem isso o produto não existe)**: fluxo nuclear, persistência real, autenticação mínima (se multi-usuário) e tratamento de erro honesto.
2. **Próxima Iteração (v0.2 — Importante, mas adiável)**: notificações avançadas, exportações, permissões granulares, analytics detalhados, personalização visual.
3. **Descartado por Agora (Não-Objetivo)**: multi-região, white-label, app nativo + web simultâneos sem validação, otimizações para milhões de usuários antes do primeiro centenar.

## 3. Riscos e Suposições de Negócio

Liste as 2–3 maiores incertezas do projeto (ex.: *"integração com API X exige homologação de 2 semanas"*, *"precisamos operar offline"*) para atacá-las logo no início (spike técnico controlado).
