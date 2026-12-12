# Limites de Payload, Uploads e Respostas de Erro

## 1. Paginação e Consultas Listadas

- Sempre imponha teto máximo em `limit` / `pageSize` (ex.: mínimo `1`, padrão `20`, máximo `100`) para evitar ataques de exaustão (`?limit=999999`).
- Valide `sortBy` contra uma **allowlist fechada** de colunas permitidas (nunca interpole string do cliente direto em `ORDER BY`).

## 2. Uploads de Arquivos

- Valide **tamanho máximo** em bytes antes de carregar tudo em memória.
- Valide **MIME type real** (magic bytes quando crítico) além da extensão informada no nome do arquivo.
- Gere nomes de armazenamento seguros (UUID) em vez de usar o nome original enviado pelo usuário (previne *path traversal* `../../`).

## 3. Respostas de Erro Padronizadas

- Retorne **HTTP 400 Bad Request** (payload malformado/sintaxe) ou **422 Unprocessable Entity** (falha semântica de validação).
- Use formato consistente com código de erro e lista clara de campos inválidos:
  ```json
  {
    "error": "VALIDATION_ERROR",
    "message": "Um ou mais campos são inválidos.",
    "fields": {
      "email": ["Formato de e-mail inválido."]
    }
  }
  ```
- Nunca exponha stack traces, queries SQL, versões de biblioteca ou nomes internos de tabelas na resposta HTTP.
