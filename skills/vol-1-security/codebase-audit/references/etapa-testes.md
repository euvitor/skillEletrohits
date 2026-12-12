# Etapa 1 — Diagnóstico de Testes e Cobertura Crítica

## 1. Ambiente de Testes

Verifique e documente:
- Qual framework de testes está configurado (JUnit, Vitest, Jest, Pytest, Go test, RSpec, etc.)?
- Existe banco/ambiente de teste isolado do banco de produção?
- Qual o comando único para executar toda a suíte?
- Se for 100% seguro (ambiente local/isolado), rode a suíte e registre quantidade de testes passando, falhando e pulados (`skip`).

## 2. Mapeamento de Fluxos Vitais

Liste os fluxos de maior impacto do domínio (ex.: Autenticação/Cadastro, Autorização/Permissões, Operações Financeiras/Checkout, Webhooks, Escrita em Recursos Críticos) e classifique cada um em:
1. **Integração real**: exercita rota/serviço + banco/persistência reais;
2. **Apenas unitário com mocks**: testa funções isoladas sem validar queries, constraints ou permissões reais;
3. **Sem cobertura alguma**: risco cego para regressões.

## 3. Sinais de Alerta Comuns

- Testes que mockam o próprio ORM/banco ou desabilitam autenticação para "passar mais rápido".
- Ausência de testes de isolamento de usuário/tenant (IDOR) ou concorrência em operações críticas.
- Suíte quebrada ou cheia de `skip` ignorados.
