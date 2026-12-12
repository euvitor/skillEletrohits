# Modos de Entrada e Priorização de Milestones

Identifique a fonte da demanda e aplique a estratégia correspondente:

## 1. Modo Greenfield (Projeto Novo / Project Brief)
- Decomponha o problema no menor caminho para um MVP utilizável.
- Defina **1 a 3 Milestones sequenciais** no máximo (ex.: `v0.1.0 - MVP Funcional`, `v0.2.0 - Hardening & Testes`).
- Entregue o Milestone 1 com 3–5 fatias verticais claras antes de detalhar fases distantes.

## 2. Modo Brownfield (Repositório Existente / Novas Features)
- Inspecione a arquitetura e os arquivos atuais para identificar pontos reais de extensão, acoplamentos e contratos existentes.
- Cada issue deve citar explicitamente os arquivos/módulos reais impactados (sem inventar caminhos fictícios).

## 3. Modo Audit-to-Backlog (A partir de `AUDITORIA.md` ou `UX_AUDITORIA.md`)
- Converta os achados críticos (`P0` e `P1`) em issues de correção estrutural agrupadas por risco/domínio (evite abrir 1 issue para cada linha trivial).
- Mantenha a referência explícita ao achado original e à verificação necessária (ex.: teste de concorrência ou validação de acesso).

## Caminho Crítico (Dependências)
Sempre explicite no plano:
1. Qual issue desbloqueia o restante (`p0-critical`);
2. Quais issues podem rodar em paralelo sem conflito de arquivos;
3. A meta de 1 frase de cada milestone.
