# O que criar com o plugin

O plugin **pandora** não constrói o projeto por você. Ele entrevista você até o projeto estar claro e entrega a documentação que uma IA (ou uma pessoa) precisa para construir com segurança. Para pedidos do dia a dia, ele também ajuda a montar um prompt completo antes de você mandar para a IA. A pergunta certa para começar é: **o que eu quero no fim?**

## Escolha pelo resultado

| Você quer… | Exemplos | Caminho |
|---|---|---|
| **Uma automação ou um agente** que trabalha sobre documentos e dados | Avisar a gestora quando alguém da equipe acumula atrasos · analisar a planilha de frequência do mês · triar pedidos que chegam por e-mail · conferir relatórios antes de enviar · montar o resumo semanal de indicadores | `/pandora:sync-docs` → `/pandora:sync-mva` → `/pandora:syncdb` |
| **Um produto com telas** para uma IA de código construir | Um app interno de agendamento · um painel de acompanhamento · um portal de cadastro de clientes · o MVP de um SaaS | `/pandora:sync-docs` → `/pandora:sync-spec` |
| **Pensar melhor uma ideia** antes de decidir qualquer coisa | "Vale a pena automatizar isso?" · "Esse plano fica de pé?" · comparar dois caminhos | `/pandora:sync-me` |
| **Dados de teste** sem expor dados reais | Uma planilha fictícia de funcionários, vendas ou atendimentos, a partir de um exemplo | `/pandora:syncdb` |
| **Um prompt melhor** para pedir algo a uma IA | Um e-mail para clientes · o resumo de uma reunião · uma análise de planilha · as instruções de um projeto no Claude ou no ChatGPT | `/pandora:claro` |

Na dúvida entre automação e produto: se o valor está no **resultado** (um alerta, uma análise, um documento), comece por um MVA. Se o valor está na **experiência de uso** (telas, cadastro, fluxo), vá para a spec. Quando for os dois, faça o MVA primeiro e a spec depois.

## O que você recebe

- **`/pandora:sync-docs`:** o glossário do projeto e o registro das decisões, com a visão, o que ficou em aberto, as suposições e os riscos.
- **`/pandora:sync-spec`:** a spec do produto (`sync/spec.md`), com requisitos, critérios de aceite, telas e direção visual, pronta para entregar a uma IA de código.
- **`/pandora:sync-mva`:** o pacote do MVA: as instruções do agente com casos de teste, os documentos e dados de referência e um manual para montar o agente.
- **`/pandora:syncdb`:** os dados em CSV ou Markdown, com um dicionário de dados.
- **`/pandora:sync-me`:** um resumo no chat, sem arquivos: a visão, as decisões, onde você discordou e o que ficou em aberto.
- **`/pandora:claro`:** o prompt completo, organizado em Contexto, Limites, Ação, Referências e Output, pronto para colar num chat novo.

## Para ir melhor

- **Comece pelo `/pandora:sync-docs`.** As outras skills partem do que ele registra e não repetem perguntas já respondidas.
- **Traga um exemplo.** Uma planilha, um e-mail típico ou um relatório que você já usa vale mais que uma descrição longa.
- **Discorde.** As skills sugerem, mas a decisão é sua. "Não sei" também é uma resposta válida: vira um ponto em aberto.
- **Não precisa de dados reais.** O `/pandora:syncdb` cria dados fictícios e realistas para testar sem expor ninguém.

Veja também: [O que é um MVA](o-que-e-um-mva.md) · [Prompts para MVA](../prompts/mva.md)
