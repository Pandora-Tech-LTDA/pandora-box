# Roadmap

Ideias que a Pandora está estudando para a Pandora Box. Nada aqui é compromisso: cada item só vira trabalho depois de ter a aplicabilidade confirmada. Quando um item avança, ele sai daqui e vira uma decisão registrada.

## Em estudo

### Componentes gerados por IA com o Pandora DS (OpenUI)

- **Skill:** `/pandora:sync-spec` e, talvez, `/pandora:sync-mva`.
- **Ideia:** quando o sistema especificado tiver um assistente ou um chat, oferecer que as respostas venham como componentes (tabelas, gráficos, formulários, botões) em vez de só texto. Para isso, a spec passaria a pedir a instalação do [OpenUI](https://github.com/thesysdev/openui) (Thesys, MIT), sempre com o Pandora DS.
- **Como entraria:** uma pergunta opcional no Bloco 4 (Arquitetura). Se a resposta for sim, a spec ganha os pacotes a instalar, a regra de que todo componente segue o padrão visual, um requisito com critério de aceite e uma etapa para montar a biblioteca de componentes.
- **Caminho preferido:** uma biblioteca de componentes do Pandora DS para o OpenUI, publicada neste repositório numa versão fixa, como já fazemos com o `pandora.css`. A alternativa é só ajustar o tema da biblioteca padrão do OpenUI, que sai mais barata mas fica menos fiel ao design system.
- **Perguntas para levantar a aplicabilidade:**
  1. Quantos dos projetos que passam pelo `sync-spec` têm assistente ou chat?
  2. "Receber componentes" vale para quem usa o sistema especificado, ou também para a própria entrevista do `sync`?
  3. Vale para o `sync-mva`? O OpenUI também gera mensagens interativas para Slack, Teams e WhatsApp.
  4. A biblioteca começa só em React ou já cobre outras tecnologias?
  5. Quando o projeto usa um design system próprio, a biblioteca passa a usar o dele, como manda a seção 6 do `sync-spec`?
- **Cuidado:** o OpenUI foi aberto em março de 2026 e as fontes divergem sobre o quanto ele está maduro. Se for adotado, a spec deve fixar uma versão.
