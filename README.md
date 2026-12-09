<div align="center">

<img src="assets/banner.png" alt="Pandora Box. Abra a caixa. O conhecimento se espalha. Skills, MCPs, guias e prompts para qualquer pessoa usar. Fundo roxo elétrico com o contorno do hexágono da Pandora na borda direita." width="100%">

<br>

## Crie projetos com IA com mais confiança

<b> ✅ Você responde às perguntas;</b> a IA organiza o que você sabe, seja num <b>prompt pronto para usar</b>, seja na <b>documentação de um projeto inteiro</b>.
Durante a conversa, você <i>vê nascer o prompt, ou o glossário, as decisões e a spec do projeto</i>, prontos para guiar a IA que vai construir.

<sub>A caixa de conhecimento aberto da Pandora: skills, guias e prompts para trabalhar com IA com critério, do primeiro passo ao uso avançado. Em breve, MCPs.</sub>

<br>

[![Baixe a última versão do plugin](https://img.shields.io/github/v/release/Pandora-Tech-LTDA/pandora-box?label=%E2%AC%87%20baixe%20a%20%C3%BAltima%20vers%C3%A3o&style=for-the-badge&color=7024AE)](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip)<br>
<sub>Um arquivo só, com todas as skills. [Como instalar](#instalação) · [Todas as versões](https://github.com/Pandora-Tech-LTDA/pandora-box/releases)</sub>

**No Claude Code**, instale pelo marketplace e receba as atualizações:

```
/plugin marketplace add Pandora-Tech-LTDA/pandora-box
/plugin install pandora@pandora-box
```

<br>

[![Licença do código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-7024AE?style=flat-square)](LICENSE)
[![Licença do conteúdo: CC BY 4.0](https://img.shields.io/badge/conte%C3%BAdo-CC%20BY%204.0-7024AE?style=flat-square)](LICENSE-CONTEUDO.md)
[![Idiomas: português e inglês](https://img.shields.io/badge/idiomas-pt--BR%20%C2%B7%20en-161018?style=flat-square)](#english)
[![Contribuições abertas](https://img.shields.io/badge/contribui%C3%A7%C3%B5es-abertas-161018?style=flat-square)](CONTRIBUTING.md)

**Português** · [English](#english)

[Produtos](#produtos) · [Instalação](#instalação) · [Organização](#como-o-repositório-está-organizado) · [Contribuir](#contribuir)

</div>

---

## Por que Pandora Box

No mito, Pandora abre a caixa e tudo o que havia dentro se espalha pelo mundo. Só a esperança fica guardada no fundo.

Aqui a caixa é aberta de propósito. O que sai dela é conhecimento: o que a Pandora aprende construindo com IA, organizado para que qualquer pessoa possa aplicar no próprio trabalho. O que fica guardado, dentro deste repositório, é a esperança de que mais pessoas abram a caixa também.

Todo o material é aberto. Leia, copie, adapte e use, citando a fonte.

---

## Produtos

<a href="skills/sync/"><img src="assets/banner-sync.png" alt="/pandora:sync. A IA pergunta. Você decide. Uma família de skills que entrevista você sobre o seu projeto até haver entendimento compartilhado e, no fim, entrega a spec ou o MVA do projeto." width="100%"></a>

### `/pandora:sync`

**Skills que entrevistam você sobre o seu projeto antes de qualquer linha ser escrita.**

A maioria dos projetos com IA começa pela ferramenta. O `/pandora:sync` começa pelas perguntas: o que você quer resolver, para quem, com quais dados e com qual critério de sucesso. A IA faz uma pergunta por vez, sugere e mostra o custo de cada sugestão. As decisões ficam com você, e nas que importam um "sim" sem motivo não basta.

No fim, você sai com o projeto documentado e com o próximo passo pronto: a **spec** para uma IA de código construir um produto com telas, ou o **MVA** para testar uma automação.

```
/pandora:sync-me (opcional) → /pandora:sync-docs → /pandora:sync-spec  (produto com telas)
                                 → /pandora:sync-mva → /pandora:syncdb  (automação ou agente)
```

Cada skill tem uma página com o que é, quando usar, como usar e o que esperar: [sync-me](skills/sync/sync-me/) · [sync-docs](skills/sync/sync-docs/) · [sync-spec](skills/sync/sync-spec/) · [sync-mva](skills/sync/sync-mva/) · [syncdb](skills/sync/syncdb/).

| Skill | O que faz | Situação |
|---|---|---|
| [`/pandora:sync-docs`](skills/sync/sync-docs/) | Entrevista sobre o projeto e registra glossário e decisões. **Ponto de partida.** | v0.1, em teste |
| [`/pandora:sync-spec`](skills/sync/sync-spec/) | Monta a spec de um produto com telas para uma IA de código construir com segurança | v0.1, em teste |
| [`/pandora:sync-mva`](skills/sync/sync-mva/) | Monta o MVA de uma automação ou agente a partir do que o `/pandora:sync-docs` registrou | v0.1, em teste |
| [`/pandora:syncdb`](skills/sync/syncdb/) | Gera bases de dados sintéticas em CSV ou Markdown a partir de um arquivo de exemplo | v0.1, em teste |
| [`/pandora:sync-me`](skills/sync/sync-me/) | Entrevista sobre uma ideia ou projeto, sem gerar arquivos. É também o método de entrevista que as outras skills usam. | v0.3, em teste |

[Conhecer o /pandora:sync ↗](skills/sync/) · [Instalar](#instalação)

### `/pandora:claro`

**Uma conversa curta para montar um prompt excelente pelo método CLARO: Contexto, Limites, Ação, Referências e Output.**

Você escreve o pedido do jeito que escreveria hoje. A IA imagina como seria o prompt ideal para ele e pergunta, uma coisa por vez, o que falta, explicando por que cada informação importa. A cada rodada você vê o que mudou no prompt, o percentual de progresso e o que ainda falta. Se preferir, diga "complete pra mim": a IA sugere e só usa depois que você confirmar. No fim, você leva o prompt pronto para colar num chat novo.

A diferença para o `/pandora:sync`: lá as perguntas são abertas e o resultado é um projeto documentado. Aqui as perguntas encaixam as respostas num framework, e o resultado é só o prompt.

| Skill | O que faz | Situação |
|---|---|---|
| [`/pandora:claro`](skills/prompt/claro/) | Monta um prompt pelo método CLARO, mostrando o progresso e o que falta | v0.1, em teste |

---

## Instalação

As skills seguem o formato aberto [Agent Skills](https://agentskills.io) e funcionam no Claude e em outros agentes compatíveis. Elas são escritas para o Claude; nas demais plataformas, o formato é compatível, mas o comportamento ainda não foi validado.

**Um arquivo só.** No Claude.ai, no Cowork e no Claude Code, todas as skills vêm juntas no plugin **pandora**: baixe [pandora-box-plugin_latest.zip](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip) e envie em *Personalizar → Plugins*, ou instale direto do repositório. Skills avulsas e demais arquivos ficam em [Skills da Pandora Box](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest).

Clique na sua plataforma:

<details>
<summary><strong>Claude.ai (navegador, desktop e celular)</strong> · Suportado</summary>

1. **Baixe o plugin [pandora-box-plugin_latest.zip](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip).** É um arquivo só, com todas as skills da Pandora Box.
2. **Envie o plugin.** Abra *Personalizar → Plugins* (em inglês, *Customize → Plugins*), clique em **Adicionar → Enviar plugin** (*Add → Upload plugin*) e escolha o `pandora-box-plugin_latest.zip`.
3. **Teste.** Em uma nova conversa, escreva: *"Use a skill sync-docs para me ajudar a entender o processo de análise de frequência dos funcionários."*

O plugin fica na sua conta e vale também no Cowork e no Claude Code.

**Para receber atualizações sozinho:** em vez de enviar o arquivo, use **Adicionar → Adicionar marketplace** (*Add marketplace*) com o endereço `https://github.com/Pandora-Tech-LTDA/pandora-box` e instale o plugin **pandora**.

**Só uma skill:** os arquivos avulsos ficam em [Skills da Pandora Box](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest) e são enviados em *Personalizar → Skills*.

</details>

<details>
<summary><strong>Claude Cowork</strong> · Suportado</summary>

O Cowork usa os plugins da sua conta do Claude. Se você já instalou pelo Claude.ai, não precisa fazer nada.

1. **Baixe o plugin [pandora-box-plugin_latest.zip](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip).**
2. **Envie o plugin** em *Personalizar → Plugins → Adicionar → Enviar plugin* (*Customize → Plugins → Add → Upload plugin*).
3. **Teste.** Abra o Cowork numa pasta de projeto e digite `/` no chat. As skills aparecem com o nome do plugin na frente, como `/pandora:sync-docs`.

Como o Cowork trabalha numa pasta do seu computador, o `/pandora:sync-docs` grava o glossário e as decisões em `sync/`, o `/pandora:sync-spec` grava a spec em `sync/spec.md` e o `/pandora:sync-mva` grava os arquivos do MVA na mesma pasta.

</details>

<details>
<summary><strong>Claude Code</strong> · Suportado</summary>

No chat do Claude Code, rode:

```
/plugin install pandora --marketplace Pandora-Tech-LTDA/pandora-box
```

Se a sua versão do Claude Code não aceitar esse comando, use os dois passos:

```
/plugin marketplace add Pandora-Tech-LTDA/pandora-box
/plugin install pandora@pandora-box
```

As skills aparecem com o nome do plugin na frente: `/pandora:sync-me`, `/pandora:sync-docs`, `/pandora:sync-spec`, `/pandora:sync-mva`, `/pandora:syncdb` e `/pandora:claro`.

</details>

<details>
<summary><strong>OpenAI Codex (CLI, extensão de IDE e app do ChatGPT)</strong> · Compatível, não testado</summary>

O Codex lê skills no formato Agent Skills. Segundo a [documentação do Codex](https://developers.openai.com/codex/skills), as skills do usuário ficam em `~/.agents/skills/` e as de um projeto em `.agents/skills/` na raiz do repositório. Abra o Codex, copie o prompt e cole no chat:

```text
Instale para mim as skills do repositório público https://github.com/Pandora-Tech-LTDA/pandora-box (branch main, pasta skills).

Dentro de skills, cada família de skills é uma subpasta (como sync e prompt). Cada subpasta de uma família que tem um arquivo SKILL.md é uma skill. Ignore a pasta _modelo.

Copie cada uma dessas subpastas, inteira, para ~/.agents/skills/<nome-da-subpasta>/. Se alguma já existir, me pergunte antes de substituir.

Apague os arquivos temporários do download. No final, me mostre uma tabela com as skills instaladas e o que cada uma faz, e me diga como começar a usar.
```

O Codex detecta skills novas sozinho. Se alguma não aparecer, reinicie.

**Atenção:** as skills foram escritas para o Claude. No Codex, o comportamento pode variar, principalmente quando uma skill chama outra (o `/pandora:sync-docs`, o `/pandora:sync-spec` e o `/pandora:sync-mva` usam o `sync-me`).

</details>

<details>
<summary><strong>VS Code com GitHub Copilot</strong> · Compatível, não testado</summary>

Segundo o [guia do padrão Agent Skills](https://agentskills.io/skill-creation/quickstart), o VS Code procura skills em `.agents/skills/` na raiz do projeto. Abra a pasta do projeto, abra o chat do Copilot em **modo agente**, copie o prompt e cole:

```text
Instale para mim as skills do repositório público https://github.com/Pandora-Tech-LTDA/pandora-box (branch main, pasta skills).

Dentro de skills, cada família de skills é uma subpasta (como sync e prompt). Cada subpasta de uma família que tem um arquivo SKILL.md é uma skill. Ignore a pasta _modelo.

Copie cada uma dessas subpastas, inteira, para .agents/skills/<nome-da-subpasta>/, na raiz deste projeto. Se alguma já existir, me pergunte antes de substituir.

Apague os arquivos temporários do download. No final, me mostre uma tabela com as skills instaladas e o que cada uma faz, e me diga como começar a usar.
```

Depois, digite `/skills` no chat do modo agente para conferir se elas aparecem.

**Atenção:** as skills foram escritas para o Claude. No Copilot, o comportamento pode variar.

</details>

<details>
<summary><strong>Outros agentes compatíveis com Agent Skills</strong> · Compatível, não testado</summary>

[Agent Skills](https://agentskills.io) é um formato aberto adotado por outros agentes. Os locais mais comuns são `.agents/skills/` na raiz do projeto (só aquele projeto) e `~/.agents/skills/` (todos os projetos). Alguns agentes usam uma pasta própria, como `.<nome-do-agente>/skills/`, ou também leem `.claude/skills/`. Confira a documentação do seu agente.

- **Manual:** baixe o .zip de cada skill em [Skills da Pandora Box](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest), descompacte e coloque a pasta da skill (por exemplo, `sync-me/`, com o `SKILL.md` dentro) no local indicado.
- **Por prompt:** se o seu agente roda comandos, use o prompt do Codex, trocando a pasta de destino pela do seu agente.

</details>

Os mesmos passos, com solução de problemas, estão em [Como instalar as skills](guias/como-instalar-skills.md).

---

## Como o repositório está organizado

| Pasta | Conteúdo |
|---|---|
| [`skills/`](skills/) | Skills: instruções empacotadas para tarefas recorrentes |
| [`design-system/`](design-system/) | Pandora DS: design system de referência, com quatro temas, para experimentos |
| [`guias/`](guias/) | Tutoriais passo a passo, do básico ao avançado |
| [`dicas/`](dicas/) | Dicas curtas: o que criar com o plugin, o que é um MVA |
| [`prompts/`](prompts/) | Prompts prontos para adaptar, como os de cada etapa de um MVA |
| [`recursos/`](recursos/) | Ferramentas, leituras e referências recomendadas |
| [`referencias/`](referencias/) | Metodologia MVA, base do `/pandora:sync-mva` e do `/pandora:syncdb`. Não faz parte do plugin |

**Por onde começar.** Se você nunca usou uma skill, abra a sua plataforma em [Instalação](#instalação). Se nunca ouviu falar de MCP, leia [O que é MCP](guias/o-que-e-mcp.md).

---

## Contribuir

Encontrou um erro, tem uma dúvida ou quer sugerir um conteúdo? Abra uma [issue](https://github.com/Pandora-Tech-LTDA/pandora-box/issues/new/choose). Para contribuir com material, leia o [guia de contribuição](CONTRIBUTING.md).

## Agradecimentos

As skills `/pandora:sync-me` e `/pandora:sync-docs` são derivadas das skills [`grilling`](https://www.aihero.dev/skills-grilling), [`grill-me`](https://www.aihero.dev/skills-grill-me) e [`grill-with-docs`](https://www.aihero.dev/skills-grill-with-docs) de **Matt Pocock** ([mattpocock/skills](https://github.com/mattpocock/skills), licença MIT). Foi delas que veio o método de entrevista de toda a família Sync. Obrigado, Matt!

O `/pandora:sync-spec` também aproveita ideias de `to-spec` (Matt Pocock, MIT), `wireframes` ([ba-toolkit](https://github.com/TakhirKudusov/ba-toolkit), MIT) e `aidlc-requirements` ([AWS](https://github.com/aws-samples/sample-aidlc-decisions-driven-skill), MIT-0). Detalhes em [`skills/sync/sync-spec/FONTES.md`](skills/sync/sync-spec/FONTES.md).

## Licença

- **Código e skills** (MCPs, scripts, exemplos e as skills): [MIT](LICENSE).
- **Conteúdo** (textos, guias e dicas): [CC BY 4.0](LICENSE-CONTEUDO.md). Use à vontade, citando a fonte.
- **Metodologia MVA** (`referencias/mva/`): © Pandora Tech LTDA, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): uso não comercial, com crédito.

---
---

<a id="english"></a>

<div align="center">

<img src="assets/banner-en.png" alt="Pandora Box. Open the box. Let knowledge spread. Skills, MCPs, guides and prompts for anyone to use. Electric purple background with the outline of the Pandora hexagon on the right edge." width="100%">

**English** · [Português](#por-que-pandora-box)

## Build projects with AI with more confidence

You answer the questions; the AI organizes what you know, either into a prompt ready to use or into the documentation of a whole project.<br>
During the conversation, you watch the prompt, or the glossary, the decisions and the project spec, take shape, ready to guide the AI that will build it.

[![Download the latest plugin version](https://img.shields.io/github/v/release/Pandora-Tech-LTDA/pandora-box?label=%E2%AC%87%20download%20the%20latest%20version&style=for-the-badge&color=7024AE)](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip)<br>
<sub>A single file with every skill. [How to install](#installation) · [All versions](https://github.com/Pandora-Tech-LTDA/pandora-box/releases)</sub>

**On Claude Code**, install from the marketplace and get updates:

```
/plugin marketplace add Pandora-Tech-LTDA/pandora-box
/plugin install pandora@pandora-box
```

</div>

## Pandora Box

**Pandora's open knowledge box.** Skills, guides and prompts for working with AI with sound judgment, from first steps to advanced use. MCPs coming soon. Most material is written in Brazilian Portuguese; the skills work in any language.

### Why Pandora Box

In the myth, Pandora opens the box and everything inside spreads across the world. Only hope remains at the bottom.

Here the box is opened on purpose. What comes out is knowledge: what Pandora learns building with AI, organized so anyone can apply it to their own work. What stays inside this repository is the hope that more people will open the box too.

Everything here is open. Read, copy, adapt and use it, with attribution.

### Products

<a href="skills/sync/README.md#english"><img src="assets/banner-sync-en.png" alt="/pandora:sync. The AI asks. You decide. A family of skills that interviews you about your project until you share the same understanding, then delivers your project's spec or MVA." width="100%"></a>

#### `/pandora:sync`

**Skills that interview you about your project before a single line is written.**

Most AI projects start with the tool. `/pandora:sync` starts with questions: what you want to solve, for whom, with which data and with which success criteria. The AI asks one question at a time, makes suggestions and shows what each suggestion costs. You make the decisions, and on the ones that matter a "yes" without a reason is not enough.

You end up with a documented project and the next step ready: the **spec** for a coding AI to build a product with screens, or the **MVA** (Minimum Viable Automation) to test an automation.

```
/pandora:sync-me (optional) → /pandora:sync-docs → /pandora:sync-spec  (product with screens)
                                 → /pandora:sync-mva → /pandora:syncdb  (automation or agent)
```

Each skill has its own page with what it is, when to use it, how to use it and what to expect: [sync-me](skills/sync/sync-me/README.md#english) · [sync-docs](skills/sync/sync-docs/README.md#english) · [sync-spec](skills/sync/sync-spec/README.md#english) · [sync-mva](skills/sync/sync-mva/README.md#english) · [syncdb](skills/sync/syncdb/README.md#english).

| Skill | What it does | Status |
|---|---|---|
| [`/pandora:sync-docs`](skills/sync/sync-docs/) | Interviews you about the project and records a glossary and decisions. **Start here.** | v0.1, testing |
| [`/pandora:sync-spec`](skills/sync/sync-spec/) | Builds the spec of a product with screens so a coding AI can build it safely | v0.1, testing |
| [`/pandora:sync-mva`](skills/sync/sync-mva/) | Builds the MVA of an automation or agent from what `/pandora:sync-docs` recorded | v0.1, testing |
| [`/pandora:syncdb`](skills/sync/syncdb/) | Generates synthetic datasets in CSV or Markdown from a sample file | v0.1, testing |
| [`/pandora:sync-me`](skills/sync/sync-me/) | Interview about an idea or project, no files created. It is also the interview method the other skills use. | v0.3, testing |

[Learn about /pandora:sync ↗](skills/sync/README.md#english)

#### `/pandora:claro`

**A short conversation to build an excellent prompt with the CLARO method: Context, Limits, Action, References and Output.**

You write the request the way you would today. The AI pictures the ideal prompt for it and asks, one thing at a time, what is missing, explaining why each piece matters. Each round shows what changed in the prompt, the progress percentage and what is still missing. If you prefer, say "complete for me": the AI suggests and only uses it after you confirm. At the end you take away a prompt ready to paste into a new chat.

The difference from `/pandora:sync`: there the questions are open and the result is a documented project. Here the questions fit your answers into a framework, and the result is just the prompt.

| Skill | What it does | Status |
|---|---|---|
| [`/pandora:claro`](skills/prompt/claro/README.md#english) | Builds a prompt with the CLARO method, showing progress and what is missing | v0.1, testing |

### Installation

The skills follow the open [Agent Skills](https://agentskills.io) format and work in Claude and other compatible agents. They are written for Claude; on other platforms the format is compatible, but behavior has not been validated yet.

**A single file.** On Claude.ai, Cowork and Claude Code, every skill comes together in the **pandora** plugin: download [pandora-box-plugin_latest.zip](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip) and upload it in *Customize → Plugins*, or install it straight from the repository. Individual skills and other files are on [Pandora Box Skills](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest).

Click your platform:

<details>
<summary><strong>Claude.ai (web, desktop and mobile)</strong> · Supported</summary>

1. **Download the plugin [pandora-box-plugin_latest.zip](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip).** It is a single file with every Pandora Box skill.
2. **Upload the plugin.** Open *Customize → Plugins*, click **Add → Upload plugin** and choose `pandora-box-plugin_latest.zip`.
3. **Test it.** In a new conversation, write: *"Use the sync-docs skill to help me understand the employee attendance analysis process."*

The plugin belongs to your account and also works in Cowork and Claude Code.

**To get updates automatically:** instead of uploading the file, use **Add → Add marketplace** with the address `https://github.com/Pandora-Tech-LTDA/pandora-box` and install the **pandora** plugin.

**Just one skill:** the individual files are on [Pandora Box Skills](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest) and go in *Customize → Skills*.

</details>

<details>
<summary><strong>Claude Cowork</strong> · Supported</summary>

Cowork uses the plugins in your Claude account. If you already installed through Claude.ai, there is nothing else to do.

1. **Download the plugin [pandora-box-plugin_latest.zip](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest/download/pandora-box-plugin_latest.zip).**
2. **Upload it** in *Customize → Plugins → Add → Upload plugin*.
3. **Test it.** Open Cowork in a project folder and type `/` in the chat. The skills show up with the plugin name in front, such as `/pandora:sync-docs`.

Because Cowork works inside a folder on your computer, `/pandora:sync-docs` saves the glossary and decisions to `sync/`, `/pandora:sync-spec` saves the spec to `sync/spec.md` and `/pandora:sync-mva` saves the MVA files to the same folder.

</details>

<details>
<summary><strong>Claude Code</strong> · Supported</summary>

In the Claude Code chat, run:

```
/plugin install pandora --marketplace Pandora-Tech-LTDA/pandora-box
```

If your Claude Code version doesn't accept that command, use the two steps:

```
/plugin marketplace add Pandora-Tech-LTDA/pandora-box
/plugin install pandora@pandora-box
```

The skills show up with the plugin name in front: `/pandora:sync-me`, `/pandora:sync-docs`, `/pandora:sync-spec`, `/pandora:sync-mva`, `/pandora:syncdb` and `/pandora:claro`.

</details>

<details>
<summary><strong>OpenAI Codex (CLI, IDE extension and ChatGPT app)</strong> · Compatible, not tested</summary>

Codex reads skills in the Agent Skills format. According to the [Codex documentation](https://developers.openai.com/codex/skills), user skills live in `~/.agents/skills/` and project skills in `.agents/skills/` at the repository root. Open Codex, copy the prompt and paste it into the chat:

```text
Install the skills from the public repository https://github.com/Pandora-Tech-LTDA/pandora-box (branch main, folder skills).

Inside skills, each skill family is a subfolder (such as sync and prompt). Each subfolder of a family that contains a SKILL.md file is a skill. Ignore the _modelo folder.

Copy each of these subfolders, in full, to ~/.agents/skills/<subfolder-name>/. If any already exists, ask me before replacing it.

Delete the temporary download files. At the end, show me a table of the installed skills and what each one does, and tell me how to get started.
```

Codex picks up new skills automatically. If one doesn't show up, restart it.

**Note:** these skills were written for Claude. In Codex, behavior may differ, especially when one skill calls another (`/pandora:sync-docs`, `/pandora:sync-spec` and `/pandora:sync-mva` use `sync-me`).

</details>

<details>
<summary><strong>VS Code with GitHub Copilot</strong> · Compatible, not tested</summary>

According to the [Agent Skills quickstart](https://agentskills.io/skill-creation/quickstart), VS Code looks for skills in `.agents/skills/` at the project root. Open the project folder, open the Copilot chat in **agent mode**, copy the prompt and paste it:

```text
Install the skills from the public repository https://github.com/Pandora-Tech-LTDA/pandora-box (branch main, folder skills).

Inside skills, each skill family is a subfolder (such as sync and prompt). Each subfolder of a family that contains a SKILL.md file is a skill. Ignore the _modelo folder.

Copy each of these subfolders, in full, to .agents/skills/<subfolder-name>/, at the root of this project. If any already exists, ask me before replacing it.

Delete the temporary download files. At the end, show me a table of the installed skills and what each one does, and tell me how to get started.
```

Then type `/skills` in agent mode chat to check that they show up.

**Note:** these skills were written for Claude. In Copilot, behavior may differ.

</details>

<details>
<summary><strong>Other Agent Skills–compatible agents</strong> · Compatible, not tested</summary>

[Agent Skills](https://agentskills.io) is an open format adopted by other agents. The most common locations are `.agents/skills/` at the project root (that project only) and `~/.agents/skills/` (all projects). Some agents use their own folder, such as `.<agent-name>/skills/`, or also read `.claude/skills/`. Check your agent's documentation.

- **Manually:** download each skill's .zip from [Pandora Box Skills](https://github.com/Pandora-Tech-LTDA/pandora-box/releases/latest), unzip it and place the skill folder (for example, `sync-me/`, with `SKILL.md` inside) in that location.
- **With a prompt:** if your agent can run commands, use the Codex prompt and change the destination folder to your agent's.

</details>

The same steps, with troubleshooting, are in [How to install the skills](guias/como-instalar-skills.md#english).

### Repository layout

| Folder | Contents |
|---|---|
| [`skills/`](skills/) | Skills: packaged instructions for recurring tasks |
| [`design-system/`](design-system/) | Pandora DS: reference design system with four themes, for experiments |
| [`guias/`](guias/) | Step-by-step guides, from basic to advanced |
| [`dicas/`](dicas/) | Short tips: what to build with the plugin, what an MVA is (in Portuguese) |
| [`prompts/`](prompts/) | Prompts ready to adapt, such as one for each MVA stage (in Portuguese) |
| [`recursos/`](recursos/) | Recommended tools, reading and references |
| [`referencias/`](referencias/) | The MVA methodology behind `/pandora:sync-mva` and `/pandora:syncdb`. Not part of the plugin |

### Contributing

Found a mistake, have a question or want to suggest content? Open an [issue](https://github.com/Pandora-Tech-LTDA/pandora-box/issues/new/choose). To contribute material, read the [contribution guide](CONTRIBUTING.md).

### Acknowledgements

`/pandora:sync-me` and `/pandora:sync-docs` are derived from **Matt Pocock**'s [`grilling`](https://www.aihero.dev/skills-grilling), [`grill-me`](https://www.aihero.dev/skills-grill-me) and [`grill-with-docs`](https://www.aihero.dev/skills-grill-with-docs) skills ([mattpocock/skills](https://github.com/mattpocock/skills), MIT license). They gave the whole Sync family its interview method. Thank you, Matt!

`/pandora:sync-spec` also draws on ideas from `to-spec` (Matt Pocock, MIT), `wireframes` ([ba-toolkit](https://github.com/TakhirKudusov/ba-toolkit), MIT) and `aidlc-requirements` ([AWS](https://github.com/aws-samples/sample-aidlc-decisions-driven-skill), MIT-0). Details in [`skills/sync/sync-spec/FONTES.md`](skills/sync/sync-spec/FONTES.md) (in Portuguese).

### License

- **Code and skills** (MCPs, scripts, examples and the skills): [MIT](LICENSE).
- **Content** (texts, guides and tips): [CC BY 4.0](LICENSE-CONTEUDO.md). Free to use with attribution.
- **MVA methodology** (`referencias/mva/`): © Pandora Tech LTDA, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): non-commercial use, with attribution.

<sub>©2026 Pandora Tech LTDA</sub>
