# Execução em Micro-Passos (Small-Step Refactoring)

## Ordem Segura de Extração (do menor risco para o maior)

1. **Passo 1 — Tipos, Constantes e Funções Puras de Domínio**:
   - Extraia primeiro lógicas puras (cálculos, formatações, mapeadores, validações sem I/O) para módulos dedicados.
   - Substitua os trechos originais por chamadas às funções extraídas.
   - **Rode build + testes.**
2. **Passo 2 — Acesso a Dados e Integrações Externas**:
   - Isole queries, repositórios e chamadas HTTP/SDK em funções ou classes de serviço dedicadas.
   - Deixe as dependências explícitas (parâmetros ou construtor).
   - **Rode build + testes.**
3. **Passo 3 — Subcomponentes / Handlers Menores**:
   - Divida blocos coesos de apresentação/orquestração, deixando o arquivo original fino e legível como ponto de entrada/coordenador.
   - **Rode build + testes.**

## Preservação de Compatibilidade Pública

- Se outros arquivos do projeto importam símbolos do arquivo original, mantenha **re-exports** no arquivo original (ou delegação direta) para evitar quebrar chamadores externos.
- Nunca deixe o repositório em estado quebrado entre um passo e outro.
- Ao concluir, apresente:
  1. Resumo antes/depois (linhas por arquivo e camadas);
  2. Resultado da suíte de testes e lint/typecheck;
  3. Lista separada de **bugs/débitos observados** (não alterados durante a refatoração) para decisão futura do usuário.
