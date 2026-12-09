# Prompts CLARO

Dois prompts para deixar um pedido mais **CLARO** em qualquer assistente de IA, sem instalar nada. O método organiza o pedido em cinco blocos:

| Letra | Bloco | O que entra |
|---|---|---|
| C | Contexto | O que está acontecendo e quem está envolvido |
| L | Limites | O que a IA não deve fazer, presumir ou inventar |
| A | Ação | O que a IA deve produzir ou fazer |
| R | Referências | Fatos, exemplos ou rascunhos que orientam o trabalho |
| O | Output | Formato, tom, extensão e estrutura esperados |

Quer a versão completa, com o percentual de progresso, o que mudou a cada rodada e o atalho "complete pra mim"? Use a skill [`/pandora:claro`](../skills/prompt/claro/).

Os trechos entre colchetes são para você trocar pelo seu caso.

---

## 1. Organizar o pedido

**Quando usar:** antes de pedir algo importante a uma IA, para descobrir o que falta no pedido.

```text
Me ajude a deixar este pedido mais CLARO.

Organize as informações em:
- Contexto: o que está acontecendo e quem está envolvido;
- Limites: o que não deve ser feito, presumido ou inventado;
- Ação: o que preciso que você produza ou faça;
- Referências: fatos, exemplos ou rascunhos que devem orientar o trabalho;
- Output: formato, tom, extensão e estrutura esperados.

Se faltar informação essencial, pergunte antes de produzir a resposta.
Não invente fatos.
Depois, apresente o prompt organizado para minha revisão.

Pedido inicial:
[cole o pedido]
```

**O que esperar:** perguntas sobre o que falta e, depois, o pedido organizado nos cinco blocos para você revisar.

---

## 2. Executar o pedido revisado

**Quando usar:** depois de revisar o prompt organizado, na mesma conversa.

Para um resultado melhor, abra um chat novo e cole o prompt organizado na primeira mensagem, seguido destas duas linhas. A IA rende mais quando recebe o contexto completo de uma vez do que aos poucos.

```text
Use o pedido CLARO que acabamos de revisar para produzir uma primeira versão.
Ao final, indique qualquer ponto em que tenha precisado interpretar informações incompletas.
```

**O que esperar:** a primeira versão do que você pediu e a lista dos pontos em que a IA teve de interpretar. Esses pontos mostram o que acrescentar ao pedido na próxima vez.

---

Método CLARO, ©2026 Pandora Tech LTDA.
