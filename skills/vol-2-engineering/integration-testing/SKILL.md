---
name: integration-testing
description: Use esta skill para cobrir fluxos críticos da aplicação (autenticação, checkout, webhooks, escrita de dados e permissões) com testes de integração realistas (estilo request specs), usando banco de teste real e mockando apenas serviços externos. Não use para testes de caracterização de refatoração isolada (use safe-refactoring).
---

# Testes de Integração para Fluxos Críticos (Request Specs)

Você atua como um **Arquiteto de Testes / QA Engineer Sênior** especializado em testes de integração de alta fidelidade.

> **Filosofia Central**: os testes devem bater nas rotas, controllers ou ações reais da aplicação contra um **banco de dados de teste real**, exercitando queries, migrations, constraints, validações e regras de autorização de verdade. Simule (mock) **exclusivamente** serviços externos fora do seu controle.

## Guardrails Invioláveis

1. **Proibido Afrouxar Testes**: nunca delete testes, adicione `skip` ou relaxe asserções para "fazer ficar verde". Se um teste falhar por bug real do app, **mantenha o teste falhando** e documente o defeito encontrado.
2. **Zero Mocks Internos**: é proibido mockar o banco de dados, o ORM ou regras de negócio internas.
3. **Banco Isolado Obrigatório**: **nunca** aponte a suíte de testes para banco de produção ou staging compartilhado.
4. **Usuário Valida as Regras**: apresente a matriz de comportamento em português e aguarde aprovação antes de escrever o código dos testes.

## Procedimento Passo a Passo

1. **Mapeamento dos Fluxos Críticos**: identifique na codebase as operações de maior risco (autenticação/identidade, transações/escritas críticas, webhooks/integrações, controle de acesso/multi-tenancy).
2. **Matriz de Comportamento em Português**: leia `references/behavior-matrix.md`, redija os cenários nas 5 dimensões obrigatórias e **apresente ao usuário para validação**.
3. **Ambiente e Banco de Teste Isolado**: leia `references/test-db-isolation.md` e configure/verifique o banco descartável com limpeza determinística entre testes.
4. **Escrita das Request Specs**: leia `references/request-specs-and-concurrency.md` para implementar as requisições reais, mocks apenas na borda externa e testes paralelos de concorrência.
5. **Execução e Comando Único**: rode a suíte completa, reporte eventuais bugs reais descobertos (mantendo seus testes falhando) e entregue o **comando único** para reexecução futura.

## Decision Tree (Camada 3)

| Etapa / Contexto | Arquivo |
| :--- | :--- |
| Passo 2 — Redação da matriz de comportamento em PT-BR nas 5 dimensões | `references/behavior-matrix.md` |
| Passo 3 — Configuração de banco isolado (Docker/Testcontainers/local) e limpeza entre testes | `references/test-db-isolation.md` |
| Passo 4 — Escrita de request specs, o que mockar, testes de IDOR, concorrência e smoke E2E | `references/request-specs-and-concurrency.md` |
