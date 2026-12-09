# Pandora DS

**Português** · [English](#english)

O design system de referência da Pandora Box: simples, moderno e pensado para experimentos. A v2 segue a linguagem do design system da Pandora no regime de produto: papel e tinta, roxo só como estado, Plus Jakarta Sans nos títulos, fios de 1px e nenhuma sombra. Ele garante telas legíveis, com bom contraste e coerentes entre si quando o projeto ainda não tem um design system próprio. É o padrão visual que o `/pandora:sync-spec` aplica nas specs.

> **Versão:** v2.0 · **Licença:** MIT · ©2026 Pandora Tech LTDA

## Temas

| Tema | Para quê |
|---|---|
| **Pandora Claro** (`claro`) | Padrão. Fundo papel, cartões brancos, texto e botão principal em tinta, roxo só como estado. |
| **Pandora Escuro** (`escuro`) | Mesma linguagem em fundo quase preto, com botão principal em pílula branca. |
| **Neutro** (`neutro`) | Grafite com destaque azul discreto, para quem não quer roxo. |
| **Alto contraste** (`alto-contraste`) | Preto, branco e amarelo, para acessibilidade máxima. |

Todas as combinações de texto passam no contraste mínimo WCAG AA (4,5:1), e as bordas de campos e controles têm pelo menos 3:1 contra o fundo. O foco continua visível no modo de cores forçadas do sistema.

**v2.0:** linguagem do novo design system da Pandora. As classes `ds-` e os nomes dos temas são os mesmos da v1, então quem usa a v1 só troca o link.

- Títulos em Plus Jakarta Sans; escala contida (corpo 13,5px, título principal até 44px com `.ds-hero`); campos seguem em 16px.
- Pílula em botões, selos, filtros e abas segmentadas; 10px em campos; 16px em cartões; modal, tabelas e réguas retos.
- Botão principal em tinta (claro) ou branco (escuro) com o novo token `--primary`; o roxo (`--accent`) marca estado. Novo `ds-btn--brand` para a ação de conversão, um por tela.
- Avisos com fio de 2px, sem fundo; progresso em fio de 3px; vazio entre dois fios; marca-texto com `.ds-mk` ou `<em>` no título.

**v1.1:** contraste do botão principal no tema escuro, bordas de campos mais fortes (`--border-strong`) e foco visível em cores forçadas.

## Como usar

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Pandora-Tech-LTDA/pandora-box@66c71d862d5d418e69f9a03c2bc1f6d3f40246d4/design-system/pandora.css">
<html data-theme="claro">
```

O endereço aponta para o commit da v2, então não muda mesmo quando o design system evoluir. A v1.1 continua disponível no commit `3d9b720cdc7b742ddd9068431e2b982aa410cbb1`. Para experimentar a versão mais recente, troque o commit por `main`.

Os componentes usam classes com o prefixo `ds-`, por exemplo `ds-btn ds-btn--primary`, `ds-input`, `ds-card`, `ds-table`, e a ênfase `ds-mk`. Veja todos funcionando nos exemplos.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`pandora.css`](pandora.css) | Tokens, os quatro temas e os componentes |
| [`tokens.json`](tokens.json) | Os mesmos tokens em JSON, para outras ferramentas |
| [`resumo-para-spec.md`](resumo-para-spec.md) | O resumo de cada tema que o `/pandora:sync-spec` coloca na spec |
| [`exemplo.html`](exemplo.html) | Cores e componentes básicos |
| [`exemplos/perfil.html`](exemplos/perfil.html) | Uma página de perfil completa |
| [`exemplos/componentes.html`](exemplos/componentes.html) | Componentes menos comuns: indicadores, etapas, arraste de arquivo, linha do tempo, acordeão e outros |

## Componentes

Botões, campos, seleção, área de texto, caixa de seleção, interruptor, cartão, selo, aviso, tabela, barra superior, navegação, abas, modal, avatar, lista, estado vazio e carregamento. Menos comuns: trilha de navegação, controle segmentado, etapas, barra de progresso, dica, notificação, acordeão, paginação, área de arraste de arquivo, linha do tempo, indicador numérico, filtro removível, tecla de atalho, grupo de avatares, divisor com texto, bloco de código e controle deslizante.

## Trocar pelo seu design system

O Pandora DS é só o ponto de partida. Para usar o seu, troque a folha de estilo e os valores do resumo na spec pelos do seu design system. O `/pandora:sync-spec` faz essa troca quando você pede.

---

<a id="english"></a>

# Pandora DS

**English** · [Português](#pandora-ds)

Pandora Box's reference design system: simple, modern and made for experiments. It keeps screens readable, with good contrast and consistent with each other, when a project has no design system of its own. It is the visual default `/pandora:sync-spec` applies to specs.

> **Version:** v2.0 · **License:** MIT · ©2026 Pandora Tech LTDA

Version 2 follows Pandora's design language for product interfaces: paper and ink, purple only for state, Plus Jakarta Sans headings, 1px rules and no shadows. Classes and theme names are the same as v1.

Themes: **Pandora Claro** (light, default), **Pandora Escuro** (dark), **Neutro** (graphite with a muted blue accent) and **Alto contraste** (high contrast). Every text pairing meets WCAG AA (4.5:1), and field and control borders reach at least 3:1 against the background.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Pandora-Tech-LTDA/pandora-box@66c71d862d5d418e69f9a03c2bc1f6d3f40246d4/design-system/pandora.css">
<html data-theme="claro">
```

Components use `ds-` classes. See [`exemplo.html`](exemplo.html), [`exemplos/perfil.html`](exemplos/perfil.html) and [`exemplos/componentes.html`](exemplos/componentes.html). To use your own design system, replace the stylesheet and the summary values in the spec; `/pandora:sync-spec` does this when you ask.
