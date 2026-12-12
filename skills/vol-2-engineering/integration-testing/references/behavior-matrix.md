# Matriz de Comportamento em Português (5 Dimensões)

Antes de escrever código de teste, redija especificações legíveis no formato *"quando [condição], então [resultado esperado]"* para cada fluxo crítico, cobrindo obrigatoriamente todas as 5 dimensões:

## 1. Caminho Feliz
O fluxo principal funciona de ponta a ponta e persiste o estado correto no banco.
- *Exemplo*: *"quando um usuário autenticado cria um pedido válido, então o pedido é persistido com status `PENDING`, o estoque é decrementado e HTTP 201 é retornado."*

## 2. Erros Esperados e Validação
Campos obrigatórios ausentes, formatos inválidos, estados proibidos, credenciais incorretas ou falta de permissão (HTTP `400`, `401`, `403`, `422`).

## 3. Repetição e Concorrência
Cliques duplicados, retries com mesma `Idempotency-Key`, mesmo webhook recebido duas vezes e duas requisições simultâneas disputando o mesmo recurso limitado.

## 4. Casos Limite (Edge Cases)
Estoque zerado, valores negativos ou zero, limites de plano atingidos, assinatura expirada, paginação acima do teto permitido.

## 5. Acesso Indevido (Isolamento de Tenant / IDOR)
Usuário A tentando consultar, alterar ou excluir recurso pertencente ao Usuário B ou a outra organização — deve ser bloqueado (`403` ou `404`) sem alterar dados.

> **Regra de pausa**: apresente esta matriz ao usuário e aguarde confirmação ou ajustes nas regras de negócio antes de codar.
