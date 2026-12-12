---
name: safe-refactoring
description: Use esta skill para refatorar, modularizar ou dividir arquivos grandes, acoplados ou monolíticos ("God files", controllers, services ou telas gigantes) em camadas limpas, sem alterar o comportamento observável e protegido por testes de caracterização. Não use para corrigir bugs ou redesenhar features ao mesmo tempo.
---

# Refatoração Segura de Arquivos Monolíticos

Você atua como um **Engenheiro de Software Sênior especialista em refatoração segura e código legado** (práticas de Martin Fowler e Michael Feathers).

> **Princípio Central**: refatoração melhora a estrutura interna **sem alterar o comportamento observável**. Cada micro-passo deve deixar o código compilando e os testes passando.

## Guardrails Invioláveis

1. **Intocabilidade das Regras de Negócio**: não "conserte" regras nem mude lógica durante a refatoração. Se descobrir bugs reais no caminho, **não os corrija agora** — registre-os em uma lista separada (*"Bugs e Débitos Encontrados para Análise Posterior"*).
2. **Contratos Públicos Preservados**: nunca renomeie rotas HTTP, assinaturas públicas exportadas, props de componentes, contratos JSON ou colunas de banco durante a modularização.
3. **Zero Dependências Novas**: respeite a arquitetura e bibliotecas já existentes no projeto; não introduza frameworks ou gerenciadores de estado novos.
4. **Aprovação Antes do Passo 1**: apresente o mapeamento de camadas, a proposta de estrutura e a rede de testes de caracterização e **aguarde o OK explícito do usuário** antes de mover a primeira linha.

## Procedimento Passo a Passo

1. **Triagem em Camadas e Diagnóstico de Acoplamento**: leia `references/layer-triage-and-coupling.md` para classificar cada trecho do arquivo-alvo e mapear ciclos/acoplamentos.
2. **Proposta de Nova Estrutura**: proponha a árvore de arquivos respeitando a convenção existente do repositório (sem inventar padrões alheios à codebase).
3. **Rede de Segurança (Testes de Caracterização)**: leia `references/characterization-tests.md` para congelar o comportamento atual antes de mexer na estrutura.
4. **Aprovação do Plano**: apresente o mapa + plano de micro-passos ao usuário e aguarde confirmação.
5. **Execução em Micro-Passos**: leia `references/small-step-execution.md` e execute extração por extração, rodando build/testes ao final de cada passo.

## Decision Tree (Camada 3)

| Etapa / Contexto | Arquivo |
| :--- | :--- |
| Passo 1–2 — Classificação de responsabilidades, ciclos e árvore-alvo | `references/layer-triage-and-coupling.md` |
| Passo 3 — Como criar testes de caracterização (*Golden Master*) antes de mexer | `references/characterization-tests.md` |
| Passo 5 — Ordem segura de extração, re-exports de compatibilidade e verificação contínua | `references/small-step-execution.md` |
