# Triagem de Segredos e Variáveis Expostas

## Superfícies de Inspeção

- Variáveis expostas ao bundle cliente: `NEXT_PUBLIC_*`, `VITE_*`, `EXPO_PUBLIC_*`, `PUBLIC_*`, `REACT_APP_*`, `BuildConfig` / `Info.plist` / `assets/` em apps mobile.
- Arquivos `.env`, `application.yml`/`properties`, configs Docker/CI e arquivos de teste com credenciais reais.
- Imports acidentais de módulos de servidor (ex.: cliente admin do banco ou SDK de pagamento com chave secreta) em código empacotado para o navegador.

## Classificação Obrigatória

| Classificação | Exemplos | Ação |
| :--- | :--- | :--- |
| **Pública por design** | Stripe Publishable Key (`pk_*`), Supabase `anon_key`, Firebase Web API key, URLs públicas | Manter, verificando restrições de domínio/CORS e RLS/Security Rules. |
| **Secreta / Vazamento Crítico** | `service_role`, Stripe Secret (`sk_*`), chaves de LLM/OpenAI, AWS/GCP credentials, JWT secrets, senhas de banco, tokens de webhook | 1. Remover imediatamente do código cliente e mover para env exclusiva do servidor.<br>2. **Exigir rotação imediata da chave** no painel do provedor (tudo que já foi buildado ou commitado está comprometido). |

## Higiene de Segredos

- Verifique se `.env` reais estão no `.gitignore` e apenas `.env.example` (com placeholders) está versionado.
- Nunca logue cabeçalhos `Authorization`, `Cookie`, tokens ou chaves de API.
