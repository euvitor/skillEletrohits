# Rede de Segurança: Testes de Caracterização

## O que São Testes de Caracterização (*Golden Master*)

Diferente de testes de especificação ideais, **testes de caracterização congelam o comportamento atual exato** do código — inclusive peculiaridades ou casos de borda já tolerados em produção.

O objetivo é criar um alarme instantâneo: se durante a refatoração uma saída mudar sem querer, o teste falha imediatamente.

## Procedimento

1. **Verifique Cobertura Existente**: se o módulo já tem testes confiáveis cobrindo os fluxos principais e casos de borda, rode-os e confirme que passam 100% antes de começar.
2. **Se Não Houver Cobertura**:
   - Identifique os pontos de entrada públicos do arquivo monolítico (rotas, funções exportadas, componentes principais).
   - Escreva testes exercitando:
     - Entradas típicas (caminho feliz);
     - Entradas vazias, nulas ou limites;
     - Caminhos de erro / exceções atuais.
   - Se o arquivo estiver acoplado demais para testar diretamente, introduza uma **costura (seam)** mínima (ex.: injetar cliente externo via parâmetro opcional com valor default igual ao atual) para permitir testar sem mudar comportamento.
3. **Valide a Rede**: rode todos os testes de caracterização e confirme **100% verdes** antes da primeira extração.
