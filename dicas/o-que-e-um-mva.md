# O que é um MVA

**MVA (Minimum Viable Automation)** é a menor automação capaz de testar se uma ideia resolve um problema real. Em vez de começar pela ferramenta ou pela integração, o MVA começa pela **dor de quem executa o trabalho**, transforma essa dor numa hipótese que dá para testar e mede o valor com baixo risco, antes de investir em dados reais, integrações e escala.

## Por que não começar pela ferramenta

A maioria das automações começa pela pergunta "o que dá para automatizar com esta ferramenta?" e descobre o problema no meio do caminho. O MVA inverte a ordem: primeiro entende o problema, depois desenha a menor automação que testa uma resposta para ele.

## As etapas

| Etapa | O que acontece | O que sai dela |
|---|---|---|
| 1. Descoberta | Conversas com quem faz o trabalho, para achar tensões reais e recorrentes | Fichas de problemas |
| 2. Priorização | Os problemas parecidos são agrupados e avaliados por frequência, valor e esforço | O problema candidato |
| 3. Modelagem | Reconstrói o processo real, o que influencia o problema e o contexto necessário | O fluxo e uma hipótese inicial |
| 4. Hipótese | Transforma a hipótese da operação numa hipótese que dá para testar | A hipótese técnica |
| 5. Contexto | Prepara dados sintéticos suficientes para testar, sem depender de integrações | O contexto do experimento |
| 6. Experimentação | Constrói, testa e conecta aos poucos às fontes reais | O MVA funcionando |
| 7. Validação | Quem vive a dor usa o MVA, e as evidências orientam a decisão | Iterar, reformular, escalar ou parar |

O ciclo se repete: o que se aprende num MVA alimenta o próximo.

## A hipótese

Todo MVA testa uma hipótese escrita assim:

> Se intervirmos em **[ponto do processo]** por meio de **[capacidade]**, esperamos reduzir **[tensão]** e produzir **[efeito]**, observável por **[métrica]**.

Exemplo: *se intervirmos no fechamento da frequência por meio de um agente que cruza a planilha com as justificativas, esperamos reduzir o tempo de conferência e os atrasos não tratados, observável pelas horas gastas no fechamento e pelo número de casos sem resposta.*

## Princípios

- O problema vem antes da automação.
- O processo que as pessoas executam é evidência; o processo documentado é só uma fonte.
- A IA organiza e evidencia; as pessoas interpretam e decidem.
- Dados sintéticos permitem aprender antes de depender da infraestrutura real.
- O MVA produz evidência para decidir, não uma obrigação de escalar.

## Como o plugin ajuda

- O **`/pandora:sync-docs`** registra o problema, o processo e as decisões.
- O **`/pandora:sync-mva`** conduz as etapas de modelagem, hipótese e contexto e entrega o pacote para montar o agente.
- O **`/pandora:syncdb`** cria o contexto sintético: os dados fictícios que o agente usa no teste.

Para se aprofundar, leia a [metodologia MVA completa](../referencias/mva/), com o whitepaper e os modelos de cada etapa.

---

*A metodologia MVA é © 2026 Pandora Tech LTDA, sob [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt_BR).*
