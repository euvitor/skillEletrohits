# Relatório de Auditoria Técnica de Codebase

> **Modo**: Somente-leitura (nenhum arquivo do projeto foi modificado).
> **Stack detectada**: [Listar linguagens, frameworks e banco/infra identificados]

## 🚨 Top 5 Riscos Críticos (Ação Imediata)

1. **[Risco Máximo]**: [Descrição objetiva, arquivo/linha e impacto real]
2. ...
3. ...
4. ...
5. ...

---

## 1. Testes e Cobertura Crítica

- **Suíte detectada**: [Framework / Comando / Status]
- **Isolamento de banco de teste**: [Sim / Não / Não verificado]

| Fluxo Crítico | Cobertura Atual | Risco (Alto/Médio/Baixo) | Ação Recomendada |
| :--- | :--- | :---: | :--- |

## 2. Segurança, Segredos e Fronteiras de Dados

| Achado | Risco (Alto/Médio/Baixo) | Arquivo e Linha | Correção Sugerida |
| :--- | :---: | :--- | :--- |

## 3. Integridade Transacional, Concorrência e Idempotência

| Achado | Risco (Alto/Médio/Baixo) | Arquivo e Linha | Correção Sugerida |
| :--- | :---: | :--- | :--- |

## 4. Performance, Resiliência e Arquitetura

| Achado / God File | Linhas / Evidência | Risco (Alto/Médio/Baixo) | Correção Sugerida |
| :--- | :---: | :---: | :--- |

## 5. Itens Não Verificados

- [Item]: [Razão técnica pela qual não foi possível auditar localmente]

---

## 🎯 Próximos Passos: Qual Skill Ativar Primeiro

Recomende explicitamente a ordem de ataque mapeando os achados para o catálogo:

- 🛡️ **Vazamentos, AuthZ/IDOR, RLS ou lógica no cliente** → `security-audit`
- 🧱 **Mass assignment, validação de payloads ou APIs terceiras sem contrato** → `input-validation-guard`
- ⚡ **Race conditions, estoque/saldo, webhooks ou idempotência** → `transaction-integrity`
- 🧪 **Fluxos críticos sem testes reais de integração** → `integration-testing`
- ✂️ **God files ou camadas misturadas bloqueando evolução** → `safe-refactoring`
- 🚀 **Queries N+1, índices ausentes ou waterfalls de latência** → `performance-audit`
- 📡 **Timeouts ausentes, logs com PII ou erros silenciosos** → `resilience-observability`
- 📋 **Transformar este `AUDITORIA.md` em Milestones e Issues no GitHub** → `github-project-planner`
- ✨ **Se quiser também auditar interface, estados e acessibilidade** → `ui-ux-audit`
