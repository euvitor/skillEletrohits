# Auditoria de BaaS e Row Level Security (RLS)

> Carregue este guia **apenas** quando o projeto expuser o banco diretamente ao cliente via BaaS (Supabase/PostgREST, Firebase/Firestore, Hasura, Appwrite ou similar).

## 1. Status do RLS / Regras de Acesso

- Mapeie todas as tabelas em schemas expostos (ex.: `public` no Postgres/Supabase).
- Liste explicitamente toda tabela sem `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`. Uma tabela exposta sem RLS permite leitura e escrita por qualquer pessoa com a chave pública (`anon_key`).

## 2. Tradução Obrigatória de Cada Policy

Para cada policy existente, traduza o efeito real em **português direto**:
> *"Usuários autenticados podem LER qualquer linha da tabela `pedidos` onde `user_id` seja igual ao `auth.uid()`."*

## 3. Armadilhas Clássicas de Falsa Segurança

- `USING (true)` ou `WITH CHECK (true)` em `INSERT`, `UPDATE` ou `DELETE` sem filtro de papel/dono.
- Policies que não distinguem `anon` de `authenticated`.
- Permitir `UPDATE` em toda a linha quando a tabela contém colunas sensíveis (`role`, `saldo`, `plano`, `status_pagamento`) — um usuário pode se auto-promover via cliente.

## 4. Policies de Mínimo Privilégio (Least Privilege)

- Isole linhas por dono/tenant (`user_id = auth.uid()` ou associação verificada na tabela de membros do tenant).
- Bloqueie alteração de colunas sensíveis no client (via triggers, views restritas, `REVOKE UPDATE (coluna)` ou exigindo mutação exclusiva via servidor/Edge Function autenticada).
- Confirme que a chave administrativa (`service_role` / Admin SDK) nunca aparece em código cliente.
