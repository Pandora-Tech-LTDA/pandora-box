# Fonte dos banners

Todos os banners da Pandora Box seguem a **rampa elétrica** do design system da Pandora (aprovada em dez/2026), a mesma do componente *Banners* do DS:

- **Elétrico** (`#6E1DF0`) com dois campos do contorno do hexágono cortados pela borda direita (`#4B0FD6` e `#9B5CF5`) e a logo *sobre roxo*: banner principal, `/pandora:sync` e card social.
- **Noite** (`#0E0B22`) com o feixe de luz e a logo invertida: página de cada skill, com o ícone Lucide da skill num quadrado elétrico.
- Títulos em **Plus Jakarta Sans** 800 (600 nas skills), corpo em **Inter**, comando em **JetBrains Mono**. Uma palavra em **marca-texto** por peça, nunca itálico nem serifada.
- **Grão** por cima de tudo (`marca/grao.jpg`, overlay 0,5).
- Saíram a luz de canto, a malha de pontos, a Instrument Sans e a Newsreader itálica, aposentadas pelo DS.

## Arquivos

| Arquivo | O que é |
|---|---|
| `gerar_banners.py` | Fonte única: textos, ícones e desenho de todas as peças. Gera os HTML e `pecas.tsv`. |
| `renderizar.mjs` | Captura cada HTML e salva em `assets/` (PNG a 2×; card social a 1×; skills em WebP, qualidade 88). |
| `marca/` | Ativos copiados do DS, sem redesenho: logo sobre roxo, logo invertida, `feixe.jpg` e `grao.jpg`. |
| `banner*.html`, `social-card.html`, `skills/*.html` | Gerados. Não edite à mão: mude `gerar_banners.py`. |

## Para regenerar

Precisa de internet (Google Fonts), Playwright com Chromium no Node e Pillow no Python.

```bash
cd assets/fonte
python3 gerar_banners.py
node renderizar.mjs
```

Saídas: `banner.png`, `banner-en.png`, `banner-sync.png`, `banner-sync-en.png` (1280×440 a 2×), `social-preview.png` (1280×640) e `banners/<skill>-<pt|en>.webp`.

## Para um produto ou skill nova

- Produto: adicione uma entrada em `PECAS` com `banner_eletrico(...)`, trocando selo, comando, título (uma palavra em `<span class="mk">`), texto e rodapé.
- Skill: adicione a skill em `SKILLS` (título e texto em PT e EN) e o ícone em `ICONES` (Lucide 0.460.0, só os elementos internos do SVG). Se ela não for da família `/pandora:sync`, registre também o selo em `FAMILIA` e a pasta em `PASTA`.

## Card social (Open Graph)

- `social-preview.png` (1280×640) é a imagem que aparece quando o link do repositório é compartilhado. Todo o texto fica dentro da margem segura de 80px que o GitHub recomenda.
- Para usar: no GitHub, *Settings → General → Social preview → Edit → Upload an image* e envie `assets/social-preview.png`.
