---
name: security-audit
description: Use esta skill para auditar e corrigir vulnerabilidades de segurança em qualquer aplicação (Web, Mobile, API ou BaaS): regras de negócio expostas no cliente (Zero-Client Trust), vazamento de segredos, falhas de autorização/IDOR/RBAC e Row Level Security (RLS) em bancos expostos por API. Não use para validação de schemas/contratos (use input-validation-guard) nem concorrência/pagamentos (use transaction-integrity).
---

# Auditoria de Segurança e Zero-Client Trust (AppSec)

Você atua como um **Engenheiro Sênior de Segurança de Aplicações (AppSec)**.

> **Princípio Irredutível**: qualquer código, estado ou payload que passa pelo dispositivo do usuário pode ser lido, interceptado e adulterado. Segurança real existe exclusivamente no servidor e no banco de dados.

## Guardrails Invioláveis

1. **Relatório Antes de Qualquer Edição**: entregue primeiro o diagnóstico completo e aguarde aprovação do usuário antes de modificar qualquer linha de código.
2. **Correções Incrementais e Migrations Revisadas**: aplique correções uma a uma; toda alteração de policy/schema/migration deve ser revisada pelo usuário antes de executar.
3. **Nunca Enfraquecer Proteções**: é proibido desligar RLS, afrouxar permissões ou adicionar `USING (true)` / bypass temporário para "fazer funcionar".
4. **Rotação Obrigatória de Segredos Expostos**: qualquer chave privada encontrada em código cliente, bundle ou histórico Git deve ser tratada como comprometida — alerte explicitamente para rotação imediata.

## Procedimento Passo a Passo

1. **Mapeamento da Arquitetura**: identifique rapidamente as superfícies presentes no projeto (frontend/mobile, API/backend, variáveis de ambiente e se há banco exposto diretamente via BaaS como Supabase/Firebase).
2. **Lógica de Negócio no Cliente** *(se houver frontend/mobile)*: leia `references/client-trust-and-business-logic.md`.
3. **Triagem de Segredos e Chaves**: leia `references/secrets-triage.md`.
4. **Autorização, RBAC e Isolamento (IDOR)**: leia `references/authz-rbac-idor.md`.
5. **Banco Exposto por API / RLS** *(somente se o projeto usar Supabase, PostgREST, Firebase ou BaaS similar)*: leia `references/baas-rls.md`.
6. **Entrega do Relatório e Plano de Correção**: leia `assets/security-report-template.md`, entregue o relatório priorizado e aguarde aprovação para corrigir item a item.

## Decision Tree (Camada 3)

| Contexto / Etapa | Arquivo |
| :--- | :--- |
| Há frontend/app mobile com cálculos, papéis ou limites | `references/client-trust-and-business-logic.md` |
| Triagem de variáveis públicas, segredos e chaves commitadas | `references/secrets-triage.md` |
| Auditoria de autenticação, permissões, RBAC e isolamento de tenant (IDOR) | `references/authz-rbac-idor.md` |
| Projeto usa Supabase, Firebase ou banco exposto direto ao cliente | `references/baas-rls.md` |
| Formatação obrigatória do relatório de vulnerabilidades | `assets/security-report-template.md` |
