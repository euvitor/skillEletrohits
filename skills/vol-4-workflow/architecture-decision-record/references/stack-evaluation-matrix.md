# Matriz de Avaliação de Stack e Alternativas

Compare entre **2 e 4 opções concretas** (incluindo sempre a opção mais simples/status quo) usando apenas os critérios que importam para o contexto real do projeto:

| Critério | O que avaliar na prática |
| :--- | :--- |
| **Aderência ao Problema** | Resolve o caso de uso principal nativamente ou exige gambiarras? |
| **Domínio da Equipe / Curva de Aprendizado** | O time (ou solo dev) já entrega rápido nisso ou vai travar semanas aprendendo? |
| **Custo Operacional (Dia 2)** | Quão caro/trabalhoso é operar, fazer backup, monitorar, atualizar e debugar em produção? |
| **Ecossistema e Maturidade** | Libs estáveis, boa documentação, comunidade ativa e facilidade de contratação/suporte? |
| **Limites de Escala Reais** | Aguenta 10× o volume esperado nos próximos 12–24 meses sem reescrita traumática? |
| **Portabilidade / Lock-in** | Quão fácil é migrar se o provedor mudar preço, limites ou descontinuar o serviço? |

## Regra do Orçamento de Inovação (*Innovation Tokens*)

Um projeto novo deveria gastar no máximo **1 ou 2 "fichas de inovação"** em tecnologias novas onde está o diferencial real do produto. Todo o resto (banco relacional sólido, fila/storage maduro, linguagem conhecida) deve favorecer escolhas estáveis e previsíveis.
