# Regras de Negócio no Cliente (Zero-Client Trust)

## O que Procurar no Frontend / Mobile

Varra componentes, stores, hooks, viewmodels e chamadas HTTP em busca de decisões críticas tomadas no cliente e aceitas sem recalcular no backend:

- **Valores Financeiros**: preço unitário, subtotal, descontos, cupons, frete, impostos ou moeda enviados no corpo da requisição e gravados diretamente.
- **Papéis e Permissões**: checagens apenas visuais (`user.role === 'admin'`, esconder botão) sem enforcement equivalente no endpoint/service do servidor.
- **Limites e Cotas de Plano**: bloqueio de criação/upload/uso checado apenas na UI.
- **Transições de Estado**: cliente enviando diretamente `{ status: "PAID" }`, `{ approved: true }` ou `{ expiresAt: "..." }`.

## Diretriz de Correção (Agnóstica de Stack)

1. O cliente envia apenas **intenções e identificadores** (ex.: `productId`, `quantity`, `couponCode`).
2. O backend busca o preço/catálogo real no banco, valida elegibilidade do cupom, recalcula todos os valores do zero e controla a máquina de estados no servidor.
3. Trate validações no frontend exclusivamente como **ergonomia de UX**, nunca como barreira de segurança.
