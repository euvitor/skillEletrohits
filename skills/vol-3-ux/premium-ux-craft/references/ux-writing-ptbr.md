# UX Writing & Microcopy em Português (PT-BR)

A interface conversa com o usuário a cada botão, título e erro. Texto robótico ou traduzido ao pé da letra derruba instantaneamente a percepção de qualidade.

## 1. Botões e CTAs Orientados à Consequência

- Use padrão **Verbo no infinitivo + Objeto claro**:
  - ❌ *"OK"*, *"Sim"*, *"Enviar"*, *"Confirmar"*
  - ✅ *"Salvar alterações"*, *"Criar conta"*, *"Excluir projeto"*, *"Copiar link"*
- Em diálogos de confirmação, o botão destrutivo deve repetir a ação exata (*"Excluir permanentemente"*) e o secundário deve ser neutro (*"Manter projeto"* ou *"Cancelar"*).

## 2. Fórmula de Mensagens de Erro Humanas

Toda mensagem de erro deve responder a duas perguntas em até 2 frases curtas:
1. **O que aconteceu** (em linguagem cotidiana, sem culpar o usuário);
2. **O que fazer agora** (próximo passo claro).

- ❌ *"Erro 422: field `password` does not match regex."*
- ✅ *"A senha precisa ter pelo menos 8 caracteres, incluindo um número."*
- ❌ *"Failed to fetch (503)."*
- ✅ *"Não conseguimos conectar ao servidor agora. Seus dados continuam salvos aqui — tente novamente em alguns segundos."*

## 3. Empty States e Onboarding Sem Fricção

- Trate telas vazias como oportunidade de ensino em 2 linhas: **O que vive aqui** + **Ação para começar**.
- Informe restrições **antes** do erro (ex.: texto de apoio *"PDF ou PNG de até 5 MB"* abaixo do campo de upload).
- Mantenha 100% de consistência de idioma e terminologia em todo o produto (nunca misturar *"Dashboard"*, *"Loading..."* e *"Salvar"* sem intenção deliberada).
