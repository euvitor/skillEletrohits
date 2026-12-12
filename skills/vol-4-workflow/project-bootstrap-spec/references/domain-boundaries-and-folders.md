# Fronteiras de Domínio e Estrutura Inicial de Pastas

## 1. Monolito Modular por Domínio (Package by Feature)

Em vez de agrupar tudo em pastas técnicas gigantes (`controllers/`, `services/`, `models/` com 50 arquivos misturados), prefira **agrupamento por capacidade de negócio (vertical)**:

```text
src/
├── modules/                # ou features/ / internal/ conforme a linguagem
│   ├── auth/               # fronteira de identidade
│   ├── billing/            # regras financeiras isoladas
│   └── orders/             # domínio central
│       ├── domain/         # regras puras (sem framework/I/O)
│       ├── data/           # repositórios / queries / clientes externos
│       └── api/            # rotas / controllers / UI entrypoints
└── shared/                 # utilitários verdadeiramente genéricos (logger, erros, config)
```

## 2. Regras de Acoplamento Limpo

- Um módulo só conversa com outro pela sua **interface pública** (nunca acessando diretamente tabelas ou internals privados de outro módulo).
- **Entidades centrais e estados**: desenhe as 3–6 entidades principais e seus estados permitidos antes de criar migrations (evita colunas booleanas soltas como `isPaid`, `isCancelled`, `isRefunded` que entram em conflito entre si).
- **Integrações externas isoladas**: toda API terceira (pagamento, e-mail, IA, storage) entra atrás de um adaptador pequeno para facilitar testes e troca futura.
