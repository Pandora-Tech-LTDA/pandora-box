# Prompts para MVA

Prompts para cada etapa de um [MVA](../dicas/o-que-e-um-mva.md). Os que usam as skills `/pandora:*` precisam do [plugin instalado](../guias/como-instalar-skills.md); os demais funcionam em qualquer assistente de IA.

Os trechos entre colchetes são para você trocar pelo seu caso.

---

## 1. Começar pelo problema

**Quando usar:** você tem uma dor na operação e quer transformá-la num projeto documentado. É o ponto de partida.

```text
/pandora:sync-docs Quero entender o processo de [fechamento da frequência dos funcionários]. Hoje [a gestora confere a planilha à mão no fim do mês e os atrasos sem justificativa passam despercebidos]. Quem sofre mais é [a gestora e o RH].
```

**O que esperar:** uma entrevista, uma pergunta por vez, começando pela sua visão. No fim, o glossário e o registro das decisões.

---

## 2. Montar o MVA

**Quando usar:** depois do `/pandora:sync-docs`, quando o projeto é uma automação ou um agente.

```text
/pandora:sync-mva
```

Se estiver em outra conversa, cole ou anexe o registro do `/pandora:sync-docs` junto.

**O que esperar:** uma tabela do que já está identificado e do que falta, perguntas só sobre as lacunas e, depois do seu aceite, o pacote do MVA.

---

## 3. Gerar dados de teste

**Quando usar:** o agente precisa de dados para o teste e você não quer (ou não pode) usar os reais.

```text
/pandora:syncdb Gere uma planilha de frequência de [40] funcionários para [outubro], com uns [5%] de atrasos e alguns casos difíceis (batida faltando, atraso justificado, feriado). Anexo a planilha real como exemplo da estrutura.
```

**O que esperar:** a estrutura que ele entendeu para você confirmar, e depois os dados em CSV com um dicionário de dados. Se o exemplo tiver dados pessoais, nada deles vai para a saída.

---

## 4. Roteiro de entrevista de descoberta

**Quando usar:** antes de escolher o problema, para conversar com quem faz o trabalho. Funciona em qualquer assistente.

```text
Vou entrevistar [uma analista de RH] sobre a rotina dela, para encontrar problemas que valham uma automação. Monte um roteiro de 40 a 60 minutos.

Comece pela rotina: um dia normal, as atividades mais frequentes e uma delas contada do começo ao fim.

Para cada tensão que aparecer, o roteiro deve levantar: nome, como se manifesta, quando aparece, como é contornada hoje, ferramentas usadas, quem mais sofre, frequência no tempo, quantas pessoas são afetadas, como seria o estado desejado e quem mais eu deveria entrevistar.

Use perguntas abertas, sem sugerir soluções.
```

---

## 5. Consolidar entrevistas e priorizar

**Quando usar:** você já fez algumas entrevistas e precisa decidir qual problema atacar primeiro. Anexe as anotações.

```text
Analise exclusivamente as entrevistas anexadas para apoiar a escolha de um problema para um MVA.

Agrupe as tensões equivalentes. Para cada grupo, extraia frequência, alcance, tempo gasto, retrabalho, custo, impacto, se impede o trabalho, riscos e ferramentas envolvidas. Nunca invente dados: quando faltar, escreva "não identificado". Diferencie fatos relatados, percepções e inferências. Aponte contradições e lacunas.

Entregue uma pré-análise explicada e destaque o que exige julgamento humano. Não escolha o problema: essa decisão é da operação e da liderança.
```

---

## 6. Formular a hipótese

**Quando usar:** o problema está escolhido e você quer uma hipótese que dê para testar.

```text
O problema é: [os atrasos sem justificativa só são vistos no fechamento do mês].
O processo hoje: [a gestora baixa a planilha, confere linha a linha e cobra as justificativas por mensagem].

Me ajude a escrever uma hipótese de MVA neste formato:
"Se intervirmos em [ponto do processo] por meio de [capacidade], esperamos reduzir [tensão] e produzir [efeito], observável por [métrica]."

Proponha duas ou três versões, diga o que cada uma testa e qual métrica dá para medir em até duas semanas. Pergunte o que faltar, uma pergunta por vez, sem inventar dados do processo.
```

---

*Os prompts 4 e 5 adaptam os modelos da [metodologia MVA](../referencias/mva/templates/), © 2026 Pandora Tech LTDA, sob [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt_BR).*
