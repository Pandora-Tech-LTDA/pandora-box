# Decisões: família de skills `sync`

## Decididas

- **Quem usa:** qualquer pessoa, sobre o próprio projeto. As skills não são ferramentas de sala de aula; o texto fala sempre em "usuário", nunca em "aluno". (Revisado: a primeira versão desta decisão era voltada a alunos, com mediação do professor.)
- **Princípio central:** o usuário deve sempre questionar. A skill não pode premiar o "sim" passivo.
- **Nome da família:** `sync` (sincronizar é de mão dupla; o objetivo é entendimento compartilhado).
- **Arquitetura**, espelhando a do original:
  - `/sync-me`: entrevista livre, sem gerar arquivos, e também o núcleo com o método de entrevista usado pelas outras skills (reúne o `grilling` e o `grill-me` do original). Pode ser invocada pelo usuário e pelo modelo. (Revisado: na primeira versão havia um núcleo separado chamado `syncing`; ele foi renomeado para `sync-me` para que o nome visível ao usuário seja o da skill que ele chama.)
  - `/sync-docs`: entrevista que registra glossário e decisões durante a sessão (equivale ao `grill-with-docs`).
  - `/sync-mva`: entrevista guiada pelas etapas e pelo núcleo da metodologia MVA.
  - `/sync-spec`: spec de um produto com telas para uma IA de código construir (decisões em `sync/decisoes.md`, D1 a D17).
  - `syncdb`: construção de bases de dados sintéticas (ver abaixo).
  - `/sync-docs`, `/sync-spec` e `/sync-mva` têm `disable-model-invocation: true` e usam o método do `sync-me`.
- **Fluxo recomendado:** `/sync-me` (opcional) → `/sync-docs` → `/sync-spec` (produto com telas) ou `/sync-mva` → `syncdb` (automação ou agente).
  - O usuário começa pelo `/sync-docs`. O `/sync-spec` e o `/sync-mva` partem do que o `/sync-docs` produziu.
  - Se o usuário começar direto pelo `/sync-mva`, a skill sugere passar pelo `/sync-docs` antes.
  - O `/sync-mva` usa o `syncdb` para criar a base sintética do MVA.
- **`syncdb`:** skill específica para construir bases de dados com dados sintéticos. Pode receber um arquivo de referência (XLS, CSV ou qualquer outro formato de dados) e gerar dados sintéticos de acordo com ele. Funciona nos dois modos: chamada pelo `/sync-mva` ou direto pelo usuário (`/syncdb`).
- **Ambiente:** Claude.ai, Claude Cowork e Claude Code (plataformas principais). Por seguirem o formato aberto Agent Skills, as skills também são documentadas para OpenAI Codex, VS Code com GitHub Copilot e outros agentes compatíveis, marcadas como "compatível, não testado". Há um guia de instalação por plataforma em `guias/instalar/`. No Claude.ai e no Cowork, a instalação é pelo envio de um .zip por skill; os .zip são gerados automaticamente (workflow `publicar-skills`) e publicados na release `skills` do GitHub, com links fixos.
- **Ritmo da entrevista:** sempre uma pergunta por vez, a que mais muda a visão primeiro, esperando a resposta antes da próxima. Não agrupa perguntas, nem as pequenas. (Revisado: a primeira versão seguia o `grilling`, em rodadas numeradas com toda a fronteira, e aceitava uma pergunta por vez como opção.)
- **Resposta recomendada:** aparece por padrão, e o usuário tem a opção de escondê-la, para responder sem ver a sugestão da IA.
- **`/sync-mva` usa as etapas 3 a 5 do MVA** (modelagem → hipótese → contexto) como árvore de decisões. Referência principal: `referencias/mva/templates/agente-construtor-mva-v0.1.md`.
- **Pacote do `/sync-mva` (v1):**
  - o prompt do agente, já com teste automatizado: alguns casos de teste (entrada + saída esperada) que o próprio agente executa para se avaliar antes de começar a trabalhar;
  - os documentos de referência (gerados com o `syncdb` quando forem dados sintéticos);
  - um manual de como montar o agente no Cowork.
- **Formato dos dados do `syncdb`:** a saída é sempre CSV ou Markdown, qualquer que seja o formato de entrada. Nunca Excel, Docs, PDF etc.
- **Entregável do `/sync-me`:** um resumo no chat ao final, com decisões tomadas, pontos de discordância do usuário, perguntas que ficaram sem resposta e o que só um protótipo resolve. Não grava arquivos.
- **Fatos:** como no `grilling`, a IA pesquisa os fatos sozinha, mas explica ao usuário o que encontrou e onde.
- **`syncdb` também pode ser invocada pelo modelo**, além de pelo usuário (`/syncdb`) e pelo `/sync-mva`.
- **Passagem do `/sync-docs` para o `/sync-mva`:** funciona em qualquer ambiente, com ou sem repositório.
  - **Registro do `/sync-docs`:** se houver sistema de arquivos ou repositório conectado, grava `sync/glossario.md` e `sync/decisoes.md` no projeto do usuário durante a sessão. Sem arquivos, entrega o registro no chat, em um bloco pronto para salvar.
  - **Aviso:** no início, o `/sync-docs` diz ao usuário onde o registro vai ficar. Se não houver onde gravar, avisa que, para continuar em outra conversa, ele precisa salvar o registro ou conectar um repositório.
  - **Busca do `/sync-mva`, nesta ordem:** (1) registro do `/sync-docs` na conversa atual; (2) arquivos em `sync/`; (3) pede ao usuário que cole ou anexe o registro; (4) se não existir, sugere rodar o `/sync-docs` antes.
- **Objetivo do `/sync-mva`:** é uma skill nova (usa o método de entrevista do `sync-me`, mas não tem equivalente no original). Serve para **montar um MVA**: entender o processo que o usuário quer automatizar, quais documentos e base de dados ele precisa e, ao final, gerar os materiais para ele montar o MVA como um projeto no Claude:
  - os documentos de contexto necessários (ex.: para uma análise de frequência de funcionários, a planilha de frequência);
  - o prompt (instruções) do projeto;
  - o manual de montagem do agente no Cowork (ver o pacote do `/sync-mva`, mais acima).
- **Encerramento do `/sync-mva`:** a entrevista segue até a própria skill concluir que entendeu. Então ela diz algo como: "Já entendi. Se você tiver mais alguma informação, me diga; senão, posso gerar agora os materiais para você montar o seu MVA." Os materiais só são gerados depois da resposta do usuário.
- **Estrutura de pastas:** cada skill fica em `skills/sync/<nome>/SKILL.md` (`sync-me`, `sync-docs`, `sync-spec`, `sync-mva`, `syncdb`). O guia de instalação copia toda subpasta com `SKILL.md`. A metodologia MVA fica fora do plugin, em `referencias/mva/` na raiz do repositório. As cópias das skills originais de Matt Pocock foram removidas: os créditos ficam no README e a licença MIT, em `sync-me/LICENSE` e `sync-docs/LICENSE` (revisado: o material ficava em `skills/sync/references/`, e o Claude Code listava como skills os `SKILL.md` originais copiados ali).
- **Créditos:** `/sync-me` e `/sync-docs` citam Matt Pocock com link para [mattpocock/skills](https://github.com/mattpocock/skills) e para a página da skill de origem. `/sync-mva` e `/syncdb` citam a metodologia MVA da Pandora Tech LTDA.
- **Documentação para iniciantes:** o README raiz lista as ferramentas e skills, e o guia `guias/como-instalar-skills.md` traz prompts prontos para instalar no Claude Code e no Cowork.

- **Situação (2026-11-19, primeira publicação):** `sync-me`, `sync-docs`, `sync-mva` e `syncdb` publicadas na versão 0.1, em teste. (Atualizada mais abaixo.)

- **Instalação em um passo:** o repositório é um marketplace de plugins (`.claude-plugin/marketplace.json`) com o plugin `pandora` (raiz em `skills/`, manifesto em `skills/.claude-plugin/plugin.json`), que reúne todas as skills. O workflow publica o plugin e um .zip por skill (ver "Releases por versão", abaixo); nos avulsos, a chave `disable-model-invocation` é removida porque o envio avulso de skills no Claude.ai não a aceita. Instaladas pelo plugin, as skills aparecem como `/pandora:<skill>`.

- **Revisão do `sync-me` (v0.2, a partir do primeiro teste real):**
  1. começa pela visão do usuário e a devolve em um parágrafo, antes de abrir decisões;
  2. assume o que é reversível ou de baixo impacto e lista como "assumi"; só vira pergunta o que sustenta a visão;
  3. riscos ficam numa lista e são oferecidos ("quer analisar os riscos?"), não impostos a cada pergunta;
  4. mostra o mapa dos temas e uma estimativa de quantas decisões faltam, atualizada a cada pergunta;
  5. respeita os temas e a ordem que o usuário trouxe;
  6. pede o motivo de um "sim" só nas decisões que sustentam a visão (substitui a regra anterior, que valia para toda decisão, e a de abrir com desafio quando o usuário aceita tudo);
  7. não pergunta o formato: sempre uma pergunta por vez (revisado; antes começava em rodadas);
  8. oferece o fechamento quando a visão está clara, mesmo com pendências;
  9. mensagens curtas: sugestão e custo em uma linha cada, contraponto só nas decisões que sustentam a visão.

- **Nova skill `/sync-spec` (decidido o nome e o papel):** gera o mapa de requisitos (`sync/spec.md`; o nome inicial `sync/requisitos.md` foi substituído, ver D18 em `sync/decisoes.md`), a documentação necessária para começar a desenvolver, incluindo a parte visual: referências, direção visual, telas e wireframes. Parte do registro do `/sync-docs` sem reentrevistar o que já foi decidido. Fontes: só as ideias de `to-spec` (Matt Pocock, MIT), `wireframes` (ba-toolkit, MIT) e `aidlc-requirements` (AWS, MIT-0), com crédito em `sync-spec/FONTES.md` (D14).
- **Próximo passo depois do `/sync-docs`:** o `/sync-docs` recomenda, com o motivo, o caminho mais coerente: **`/sync-mva`** quando o projeto é uma automação ou um agente que trabalha sobre documentos e dados e precisa testar valor rápido; **`/sync-spec`** quando é um produto ou software com telas, que vai ser desenvolvido. Quando for os dois (uma automação que depois vira produto), recomenda MVA primeiro e spec depois. A escolha final é do usuário.
- **Design system de referência:** a família terá um design system básico, pronto para usar quando o usuário não tiver marca, com pelo menos dois temas genéricos da Pandora: **claro** e **escuro**. Serve de padrão para a direção visual e as prévias do `/sync-spec`.

- **Situação (2026-11-19):** `/sync-spec` publicada na versão 0.1, em teste, junto com o Pandora DS v1 (`design-system/`). Cada skill tem uma página própria (`README.md` na pasta da skill) com o que é, quando usar, como usar e resultados esperados. Plugin 0.3.0.

- **Revisão pós-auditoria (plugin 0.3.1):** registro do `/sync-docs` com seções Visão, Em aberto, Suposições e Riscos; contradições entre `sync-me`, `sync-docs` e `sync-mva` resolvidas; eficiência no `/sync-spec`; Pandora DS v1.1 com contraste corrigido; `sync-me` na versão 0.2 nas páginas.
- **Licença do MVA:** o material da metodologia MVA (`referencias/mva/`) é © Pandora Tech LTDA, sob **CC BY-NC 4.0** (uso não comercial, com crédito). As skills (texto e código) seguem MIT; o restante do conteúdo do repositório, CC BY 4.0.

- **Nome dos comandos na documentação:** sempre com o prefixo do plugin, `/pandora:sync-me`, `/pandora:sync-docs`, `/pandora:sync-spec`, `/pandora:sync-mva` e `/pandora:syncdb`. O guia de instalação explica que, nas skills avulsas, o comando fica sem o prefixo.

- **Pandora DS v2 (plugin 0.3.4):** o padrão visual que o `/sync-spec` coloca nas specs passa a ser o Pandora DS v2, na linguagem do novo design system da Pandora (D20 em `sync/decisoes.md`). Mesmas classes e temas da v1; muda o resumo de cada tema e o link fixo da folha de estilo.

## Em aberto

- Testar a `/sync-spec` num projeto real e ajustar.

- **Releases por versão (plugin 0.3.2):** cada versão do plugin (a `version` de `skills/.claude-plugin/plugin.json`) tem uma release própria no GitHub, com tag `v<versão>`, marcada como a mais recente. O plugin se chama `pandora-box-plugin_v<versão>.zip`, e a release traz também uma cópia `pandora-box-plugin_latest.zip`; as skills avulsas mantêm o nome `<skill>.zip`. A documentação usa `releases/latest/download/pandora-box-plugin_latest.zip`, um link de download direto que não muda a cada versão. Um novo push na `main` sem mudar a versão atualiza a release dessa versão. A antiga release `skills` (com `pandora.zip`) continua sendo atualizada só para não quebrar links já compartilhados.
- **Releases imutáveis (plugin 0.3.5):** o repositório passou a usar releases imutáveis: uma release publicada não aceita novos arquivos e sua tag não pode ser reaproveitada. O workflow agora cria a release como rascunho, envia os `.zip` e só então publica. Consequências: um push sem mudar a versão não publica nada (o job deixa um aviso), então toda mudança nas skills que deve chegar aos usuários precisa subir a `version`; a release antiga `skills` ficou congelada no estado de 19/11/2026; e a tag `v0.3.4` ficou sem arquivos (a publicação falhou no meio), por isso a versão seguinte é a 0.3.5, com o mesmo conteúdo.
