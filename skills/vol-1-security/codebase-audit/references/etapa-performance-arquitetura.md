# Etapa 4 — Performance, Resiliência e Débito Arquitetural

## 1. Gargalos Evidentes de Performance

- **Queries N+1**: laços (`for`, `map`, `forEach`) disparando consultas ao banco ou chamadas HTTP sequenciais por item.
- **Waterfalls Assíncronos**: operações independentes aguardadas em série em vez de paralelizadas.
- **Consultas sem Paginação ou Índices**: listagens que trazem tabelas inteiras ou filtram colunas de alta cardinalidade sem índice aparente nas migrations/schemas.

## 2. Resiliência e Observabilidade

- Chamadas externas (HTTP/SDKs) possuem **timeout explícito**?
- Falhas críticas são engolidas silenciosamente (`catch {}` vazio) ou expõem stack traces ao cliente?
- Logs registram dados sensíveis/PII (senhas, tokens, CPF, cartões) em texto plano?

## 3. Separação de Responsabilidades e God Files

- Com base no resultado do `scripts/quick-scan.py`, inspecione os maiores arquivos da base de código.
- Verifique se misturam camadas distintas no mesmo arquivo (apresentação/controller + regra de negócio + acesso a banco/SDKs externos).
- Indique o **candidato #1** com maior risco e urgência para refatoração segura.
