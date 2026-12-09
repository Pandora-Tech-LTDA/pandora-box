# Resumo dos temas para a spec

O `/sync-spec` copia para a spec o bloco do tema escolhido, sem alterar. Assim a IA de código aplica o padrão visual mesmo sem abrir o link. Ao mudar de versão o design system, este arquivo muda junto.

## Pandora Claro

```markdown
### Padrão visual: Pandora DS v2, tema Pandora Claro

- **Folha de estilo:** `https://cdn.jsdelivr.net/gh/Pandora-Tech-LTDA/pandora-box@66c71d862d5d418e69f9a03c2bc1f6d3f40246d4/design-system/pandora.css` com `<html data-theme="claro">`. Sem acesso ao link, use os valores abaixo.
- **Fontes:** Plus Jakarta Sans 600 nos títulos (tracking -0.032em); Inter 400/500 no texto; JetBrains Mono só para código e atalhos.
- **Tamanhos (tetos):** corpo 13,5px; menus, rótulos e botões 12,5px; metadados 11,5px; títulos de cartão 15px, de seção 21px e de página 28px; título principal no máximo 44px; **campos de formulário 16px**. O contraste entre título e texto vem do peso, não do tamanho.
- **Cores:** fundo `#F1EFF2` · superfície (cartões, campos) `#FFFFFF` · superfície 2 `#E7E4E9` · texto `#161018` · texto secundário `#4A444C` · apagado `#59535B` · fio `#D5D2D7` · borda de campo `#8D8695`.
- **Botão principal:** pílula em tinta `#161018` com texto `#FFFFFF`. Botão secundário em pílula com fio. Botão de conversão `#7024AE` (texto `#FFFFFF`), no máximo um por tela.
- **Destaque:** `#7024AE` só como estado: item ativo, seleção, progresso e foco (`#A855F7`); link `#6A1FA6`. Ênfase de título em marca-texto (`.ds-mk`), uma por tela.
- **Situação:** sucesso `#14743A` · perigo `#B91C1C` (botão de perigo `#B91C1C`) · atenção `#8A5A00`. Sempre acompanhadas de texto; avisos com fio de 2px à esquerda, sem fundo colorido.
- **Forma:** pílula em botões, selos e filtros; 10px em campos e menus; 16px em cartões; modal, tabelas e réguas retos; fios de 1px; sem sombras, brilhos nem degradês.
- **Espaço:** múltiplos de 4px (4, 8, 12, 16, 24, 32, 48, 64); largura máxima de 1080px.
- **Acessibilidade:** contraste mínimo WCAG AA (4,5:1 no texto, 3:1 em bordas de campo e foco); foco sempre visível; respeitar `prefers-reduced-motion`; tela de 390px sem rolagem lateral.
- **Estados de toda tela:** carregando, vazio, erro e sucesso.
```

## Pandora Escuro

```markdown
### Padrão visual: Pandora DS v2, tema Pandora Escuro

- **Folha de estilo:** `https://cdn.jsdelivr.net/gh/Pandora-Tech-LTDA/pandora-box@66c71d862d5d418e69f9a03c2bc1f6d3f40246d4/design-system/pandora.css` com `<html data-theme="escuro">`. Sem acesso ao link, use os valores abaixo.
- **Fontes:** Plus Jakarta Sans 600 nos títulos (tracking -0.032em); Inter 400/500 no texto; JetBrains Mono só para código e atalhos.
- **Tamanhos (tetos):** corpo 13,5px; menus, rótulos e botões 12,5px; metadados 11,5px; títulos de cartão 15px, de seção 21px e de página 28px; título principal no máximo 44px; **campos de formulário 16px**. O contraste entre título e texto vem do peso, não do tamanho.
- **Cores:** fundo `#0A0A0B` · superfície (cartões, campos) `#141415` · superfície 2 `#1E1D20` · texto `#EBEBEB` · texto secundário `#B9B9B9` · apagado `#8A8A8B` · fio `#363637` · borda de campo `#6E6E70`.
- **Botão principal:** pílula branca `#FFFFFF` com texto `#000000`. Botão secundário em pílula com fio. Botão de conversão `#8B3FD1` (texto `#FFFFFF`), no máximo um por tela.
- **Destaque:** `#8B3FD1` só como estado: item ativo, seleção, progresso e foco (`#A855F7`); link `#C9A6E8`. Ênfase de título em marca-texto (`.ds-mk`), uma por tela.
- **Situação:** sucesso `#4ADE80` · perigo `#F87171` (botão de perigo `#C9363C`) · atenção `#F2C14E`. Sempre acompanhadas de texto; avisos com fio de 2px à esquerda, sem fundo colorido.
- **Forma:** pílula em botões, selos e filtros; 10px em campos e menus; 16px em cartões; modal, tabelas e réguas retos; fios de 1px; sem sombras, brilhos nem degradês.
- **Espaço:** múltiplos de 4px (4, 8, 12, 16, 24, 32, 48, 64); largura máxima de 1080px.
- **Acessibilidade:** contraste mínimo WCAG AA (4,5:1 no texto, 3:1 em bordas de campo e foco); foco sempre visível; respeitar `prefers-reduced-motion`; tela de 390px sem rolagem lateral.
- **Estados de toda tela:** carregando, vazio, erro e sucesso.
```

## Neutro

```markdown
### Padrão visual: Pandora DS v2, tema Neutro

- **Folha de estilo:** `https://cdn.jsdelivr.net/gh/Pandora-Tech-LTDA/pandora-box@66c71d862d5d418e69f9a03c2bc1f6d3f40246d4/design-system/pandora.css` com `<html data-theme="neutro">`. Sem acesso ao link, use os valores abaixo.
- **Fontes:** Plus Jakarta Sans 600 nos títulos (tracking -0.032em); Inter 400/500 no texto; JetBrains Mono só para código e atalhos.
- **Tamanhos (tetos):** corpo 13,5px; menus, rótulos e botões 12,5px; metadados 11,5px; títulos de cartão 15px, de seção 21px e de página 28px; título principal no máximo 44px; **campos de formulário 16px**. O contraste entre título e texto vem do peso, não do tamanho.
- **Cores:** fundo `#FFFFFF` · superfície (cartões, campos) `#F5F5F4` · superfície 2 `#ECEBE9` · texto `#1C1917` · texto secundário `#44403C` · apagado `#6B6560` · fio `#E5E2DE` · borda de campo `#8A847E`.
- **Botão principal:** pílula `#1F3A5F` com texto `#FFFFFF`. Botão secundário em pílula com fio. Botão de conversão `#1F3A5F` (texto `#FFFFFF`), no máximo um por tela.
- **Destaque:** `#1F3A5F` só como estado: item ativo, seleção, progresso e foco (`#3B82F6`); link `#1F4E8C`. Ênfase de título em marca-texto (`.ds-mk`), uma por tela.
- **Situação:** sucesso `#15703A` · perigo `#B42318` (botão de perigo `#B42318`) · atenção `#8A5A00`. Sempre acompanhadas de texto; avisos com fio de 2px à esquerda, sem fundo colorido.
- **Forma:** pílula em botões, selos e filtros; 10px em campos e menus; 16px em cartões; modal, tabelas e réguas retos; fios de 1px; sem sombras, brilhos nem degradês.
- **Espaço:** múltiplos de 4px (4, 8, 12, 16, 24, 32, 48, 64); largura máxima de 1080px.
- **Acessibilidade:** contraste mínimo WCAG AA (4,5:1 no texto, 3:1 em bordas de campo e foco); foco sempre visível; respeitar `prefers-reduced-motion`; tela de 390px sem rolagem lateral.
- **Estados de toda tela:** carregando, vazio, erro e sucesso.
```

## Alto contraste

```markdown
### Padrão visual: Pandora DS v2, tema Alto contraste

- **Folha de estilo:** `https://cdn.jsdelivr.net/gh/Pandora-Tech-LTDA/pandora-box@66c71d862d5d418e69f9a03c2bc1f6d3f40246d4/design-system/pandora.css` com `<html data-theme="alto-contraste">`. Sem acesso ao link, use os valores abaixo.
- **Fontes:** Plus Jakarta Sans 600 nos títulos (tracking -0.032em); Inter 400/500 no texto; JetBrains Mono só para código e atalhos.
- **Tamanhos (tetos):** corpo 13,5px; menus, rótulos e botões 12,5px; metadados 11,5px; títulos de cartão 15px, de seção 21px e de página 28px; título principal no máximo 44px; **campos de formulário 16px**. O contraste entre título e texto vem do peso, não do tamanho.
- **Cores:** fundo `#000000` · superfície (cartões, campos) `#000000` · superfície 2 `#111111` · texto `#FFFFFF` · texto secundário `#FFFFFF` · apagado `#E6E6E6` · fio `#FFFFFF` · borda de campo `#FFFFFF`.
- **Botão principal:** pílula `#FFD400` com texto `#000000`. Botão secundário em pílula com fio. Botão de conversão `#FFD400` (texto `#000000`), no máximo um por tela.
- **Destaque:** `#FFD400` só como estado: item ativo, seleção, progresso e foco (`#FFD400`); link `#FFD400`. Ênfase de título em marca-texto (`.ds-mk`), uma por tela.
- **Situação:** sucesso `#7CFFB2` · perigo `#FF8A8A` (botão de perigo `#FF8A8A`) · atenção `#FFD400`. Sempre acompanhadas de texto; avisos com fio de 2px à esquerda, sem fundo colorido.
- **Forma:** pílula em botões, selos e filtros; 10px em campos e menus; 16px em cartões; modal, tabelas e réguas retos; fios de 1px; sem sombras, brilhos nem degradês.
- **Espaço:** múltiplos de 4px (4, 8, 12, 16, 24, 32, 48, 64); largura máxima de 1080px.
- **Acessibilidade:** contraste mínimo WCAG AA (4,5:1 no texto, 3:1 em bordas de campo e foco); foco sempre visível; respeitar `prefers-reduced-motion`; tela de 390px sem rolagem lateral.
- **Estados de toda tela:** carregando, vazio, erro e sucesso.
```
