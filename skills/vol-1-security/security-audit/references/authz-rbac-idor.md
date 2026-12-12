# Autorização, RBAC e Prevenção de IDOR

Autenticação responde *"quem é você?"*. Autorização responde *"você pode fazer isso neste recurso específico?"*. A falha mais comum em APIs geradas por IA é checar autenticação, mas esquecer autorização por recurso (**IDOR / BOLA**).

## Checklist de Auditoria

1. **Isolamento de Posse / Tenant (IDOR / BOLA)**:
   - Toda consulta ou mutação por ID (`GET/PUT/PATCH/DELETE /orders/:id`) filtra explicitamente pelo dono/organização autenticado (`WHERE id = :id AND tenant_id = :authTenantId`) ou valida posse antes de agir?
   - IDs previsíveis (inteiros sequenciais) sem checagem de posse permitem enumeração trivial de dados de terceiros.
2. **Controle de Acesso por Papel/Escopo (RBAC / ABAC)**:
   - Endpoints administrativos, webhooks internos e ações destrutivas validam o papel/permissão vindo da **sessão/token verificado no servidor** (nunca de campo enviado no body ou query string)?
   - Alteração de papel/plano/permissão é restrita a administradores e protegida contra auto-promoção?
3. **Sessões e Tokens**:
   - Tokens JWT validam assinatura, algoritmo esperado (`alg`), expiração (`exp`) e emissor/audiência (`iss`/`aud`)?
   - Cookies de sessão usam `HttpOnly`, `Secure` e `SameSite` adequado?
   - Existe controle de taxa (*rate limiting*) em login, recuperação de senha, OTP e convites?

## Regra de Negação Padrão (Default Deny)

- Qualquer rota ou operação sem regra explícita de permissão deve negar acesso por padrão (HTTP `401` se não autenticado, `403` se autenticado sem permissão).
- Para recursos privados de outros usuários, avalie retornar `404` quando evitar enumeração de existência for importante.
