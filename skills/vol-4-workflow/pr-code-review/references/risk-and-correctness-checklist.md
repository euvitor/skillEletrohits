# Checklist de Risco, Corretude e Qualidade em PRs

Analise o diff passando rapidamente por estes 6 filtros de alto sinal:

## 1. Corretude e Casos de Borda
- Entradas vazias, nulas, listas com 0 itens, valores negativos, fusos horários/UTC e erros de arredondamento monetário (float vs. centavos/BigDecimal) estão tratados?
- Todos os ramos `if/else`, `switch` e exceções têm comportamento definido?

## 2. Segurança e Controle de Acesso
- Novas rotas/ações verificam autenticação **e** autorização/posse do recurso (IDOR)?
- Algum segredo, token, dado pessoal (PII) ou payload cru está sendo logado ou exposto ao cliente?
- Inputs externos são validados com allowlist antes de tocar banco ou serviços?

## 3. Concorrência e Idempotência
- Há padrão *Read-Modify-Write* em recurso limitado sem lock/update atômico/constraint?
- Retries ou duplo clique podem duplicar registros, cobranças ou notificações?

## 4. Performance Evidente
- O PR introduz query N+1 dentro de loop, falta de paginação ou chamadas independentes em série (waterfall)?
- Há chamada HTTP/SDK externa sem timeout explícito?

## 5. Observabilidade e Tratamento de Erros
- Existe `catch {}` silencioso escondendo falha relevante?
- Erros retornam mensagens limpas ao cliente sem vazar detalhes internos?

## 6. Testes com Valor Real
- O PR testa o comportamento novo (caminho feliz + pelo menos 1 falha/edge case) ou apenas mocka tudo para inflar cobertura?
- Algum teste existente foi enfraquecido ou marcado com `skip` para passar?
