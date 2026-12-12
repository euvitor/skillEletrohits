# Triagem em Camadas e Diagnóstico de Acoplamento

## 1. Catálogo de Responsabilidades

Classifique cada função, método, classe, hook ou constante do arquivo monolítico em uma das três camadas:

1. **Camada de Apresentação / Transporte (UI, Controllers, Handlers HTTP/CLI)**:
   - Templates, componentes visuais, captura de eventos do usuário, parsing HTTP, status codes e estados transitórios de UI (`isLoading`, `isOpen`).
2. **Camada de Domínio / Regras de Negócio (Pura)**:
   - Cálculos, fórmulas, políticas de desconto, regras de permissão, validações de domínio e transformações puras (entrada → saída determinística, sem I/O).
3. **Camada de Dados e Infraestrutura (I/O)**:
   - Queries SQL/ORM, repositórios, clientes HTTP, filas, storage de arquivos e SDKs externos.

## 2. Diagnóstico de Obstáculos Antes de Mover Código

Aponte explicitamente:
- **Dependências Cruzadas / Ciclos**: código de UI ou domínio chamando banco diretamente, ou infraestrutura dependendo de estado visual.
- **Estado Global / Implícito**: singletons mutáveis, variáveis de módulo compartilhadas ou contextos acessados sem injeção explícita.
- **Lógica Duplicada**: blocos quase idênticos que podem convergir para uma única função pura.

## 3. Árvore-Alvo Idiomática

Adapte a estrutura proposta à convenção real do projeto (ex.: pacotes por feature em Java/Kotlin, módulos por domínio em Python/Go, pastas `features/<domínio>/{components,hooks,services,domain}` em React/TS). Mantenha o mínimo de arquivos necessários — evite fragmentação excessiva.
