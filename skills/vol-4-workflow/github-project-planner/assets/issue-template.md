### [Título]: `<tipo>(<escopo>): <descrição no imperativo>`
*Exemplo: `feat(simulacao): implementar cálculo de parcelas decrescentes SAC e custos de ITBI`*

#### 🎯 Contexto & Motivação
Explicação direta (2 a 3 linhas) do problema que esta issue resolve e do impacto no produto.

#### 🛠️ Escopo Técnico & Arquivos Envolvidos
- **Regras de negócio / Contratos**: descrever invariantes, validações e comportamentos esperados.
- **Arquivos-alvo prováveis**:
  - `caminho/real/do/servico`
  - `caminho/real/da/rota-ou-tela`

#### ✅ Definition of Done (Critérios de Aceite)
- [ ] Regra principal implementada conforme especificação.
- [ ] Casos de borda (valores zerados, nulos, duplicidade ou acesso indevido) tratados graciosamente.
- [ ] Testes automatizados cobrindo caminho feliz e principais falhas.
- [ ] Build, lint e suíte de testes passando sem regressões.

#### 🏷️ Metadados
- **Milestone**: `v0.1.0 - Nome do Marco`
- **Labels**: `enhancement`, `backend`, `p0-critical`
- **Relações**: Bloqueia #X | Depende de #Y
