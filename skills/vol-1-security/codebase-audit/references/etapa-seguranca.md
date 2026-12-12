# Etapa 2 — Segurança, Segredos e Fronteiras de Dados

## 1. Confiança no Cliente (Zero-Client Trust)

- Identifique cálculos de preços, descontos, frete, cotas de plano ou checagens de permissão (`isAdmin`, `role`) confiando apenas no frontend ou no payload enviado pelo cliente.
- Verifique se o backend valida identidade, permissão e integridade do recurso no servidor.

## 2. Segredos e Exposição Pública

- Revise variáveis com prefixos expostos ao bundle cliente (`NEXT_PUBLIC_*`, `VITE_*`, `EXPO_PUBLIC_*`, `REACT_APP_*`, configs mobile embutidas) e arquivos de configuração commitados.
- Classifique cada chave encontrada como **Pública por design** ou **Secreta (vazamento crítico)**.

## 3. Controle de Acesso e BaaS (quando aplicável)

- Verifique proteção contra IDOR (usuário A acessando/editando recurso do usuário B).
- Se o projeto usar BaaS com acesso direto do cliente (ex.: Supabase, Firebase), verifique se Row Level Security (RLS) / Security Rules estão ativados e se existem regras permissivas (`USING (true)`, `WITH CHECK (true)` ou ausência de checagem de usuário autenticado).

## 4. Fronteiras de Dados (Inbound e Outbound)

- **Inbound**: procure payloads repassados diretamente ao banco/ORM sem allowlist (*Mass Assignment*, ex.: `...req.body`, `data: body`, DTOs abertos) e listagens sem limite máximo de paginação.
- **Outbound**: identifique consumo de APIs terceiras com casting estático cego (`as Tipo`, `JSON.parse`) sem validação em runtime.
