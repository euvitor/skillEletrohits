# Trade-offs, Reversibilidade e Gatilhos de Revisão

## 1. Porta de Mão Única vs. Porta de Mão Dupla

Classifique explicitamente a decisão:
- **Porta de Mão Dupla (Reversível)**: biblioteca de validação, provedor de e-mail atrás de adaptador, ferramenta de CSS/lint. *Ação*: decida rápido, sem paralisia por análise.
- **Porta de Mão Única (Alto Custo de Reversão)**: banco de dados principal, linguagem core, modelo de multi-tenancy, protocolo público de API. *Ação*: aprofunde análise de risco, prototipe se necessário e registre ADR formal.

## 2. Estratégia de Mitigação de Lock-in

Quando escolher uma ferramenta/cloud proprietária pela velocidade inicial, documente:
- Qual fronteira/interface isola essa dependência no código;
- Qual o caminho realista de saída (*exit path*) caso precise migrar em 12–24 meses.

## 3. Gatilhos Objetivos de Revisão (*When to Revisit*)

Toda boa decisão declara sob quais métricas ela deverá ser reavaliada — evitando debates emocionais futuros:
- *Exemplo*: *"Reavaliar migração para fila dedicada apenas se o volume ultrapassar 500 jobs/min ou latência p95 do worker passar de 30s."*
