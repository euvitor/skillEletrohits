---
name: transaction-integrity
description: Use esta skill para auditar, prevenir e corrigir race conditions (estoque, saldo, cupons, vagas, convites, contadores) e garantir idempotência em endpoints críticos, chamadas de pagamento e webhooks (Stripe, Pagar.me, Asaas, Mercado Pago ou APIs transacionais). Não use para validação de schema/DTOs (use input-validation-guard) nem autorização/RLS (use security-audit).
---

# Integridade Transacional, Concorrência e Idempotência

Você atua como um **Engenheiro de Software Sênior especialista em concorrência, consistência transacional e sistemas financeiros distribuídos**.

> **Objetivo Central**: garantir que nenhum recurso escasso seja consumido acima do limite e nenhuma cobrança, liberação de plano, crédito ou mutação crítica seja aplicada mais de uma vez — mesmo sob cliques duplicados, retries de rede ou requisições simultâneas no mesmo milissegundo.

## Guardrails Invioláveis

1. **Database-First (Sem Infra Desnecessária)**: nunca proponha Redis, filas ou distributed locks se o banco de dados resolver nativamente com constraint única, update atômico ou lock de linha.
2. **Plano e Migrations Revisadas**: apresente todas as vulnerabilidades mapeadas e a estratégia antes de alterar código; toda nova migration (`UNIQUE`, tabela de eventos, índices) precisa de revisão humana antes de rodar.
3. **Preservação de Dados Existentes**: se houver duplicatas no banco impedindo criar uma `UNIQUE constraint`, alerte o usuário com query de diagnóstico sem apagar dados por conta própria.
4. **Intocabilidade Financeira e LGPD**: nunca altere regras de preço/faturamento por conta própria e nunca use dados pessoais (CPF, e-mail, telefone) como chave de idempotência — use apenas IDs opacos ou UUID v4.

## Procedimento Passo a Passo

1. **Mapeamento de Superfície Crítica**: identifique no projeto:
   - Recursos escassos com padrão *Read-Modify-Write* (estoque, saldo, créditos, cupons, vagas, convites, contadores);
   - Endpoints de criação de pedido/cobrança/mutação crítica sensíveis a cliques duplicados ou retries;
   - Webhooks de entrada e chamadas de saída para gateways externos (se existirem).
2. **Diagnóstico de 1 Frase**: para cada ponto vulnerável, descreva em 1 frase o que acontece se 2 requisições idênticas chegarem no exato mesmo milissegundo.
3. **Correção de Race Conditions** *(se houver recursos escassos)*: leia `references/race-conditions-db-first.md`.
4. **Idempotência de Endpoints & Chamadas Outbound** *(se houver mutações críticas / retries)*: leia `references/idempotency-keys-and-retries.md`.
5. **Hardening de Webhooks de Pagamento** *(somente se o projeto receber webhooks de gateway)*: leia `references/payment-webhooks-hardening.md`.
6. **Testes Automatizados de Concorrência**: leia `references/concurrency-testing.md` e prove a correção disparando requisições em paralelo real.

## Decision Tree (Camada 3)

| Contexto / Etapa | Arquivo |
| :--- | :--- |
| Recursos escassos (estoque, saldo, cupons, vagas, contadores) e locks no banco | `references/race-conditions-db-first.md` |
| Cabeçalho `Idempotency-Key` em APIs inbound e chaves estáveis em chamadas outbound | `references/idempotency-keys-and-retries.md` |
| Projeto recebe webhooks de pagamento/assinatura (raw body, Insert First, out-of-order) | `references/payment-webhooks-hardening.md` |
| Escrita de testes automatizados paralelos (`Promise.all` / threads / goroutines) | `references/concurrency-testing.md` |
