"""Gera o HTML de todos os banners da Pandora Box na rampa elétrica do Pandora DS (dez/2026).

Uso: python3 gerar_banners.py   (depois: node renderizar.mjs, ver LEIA-ME.md)

Duas superfícies, as mesmas do componente Banners do DS:
- elétrico (#6E1DF0) com dois campos do contorno do hexágono na borda direita
  (pd-ultra e pd-medio) e a logo "sobre roxo": banner principal, /pandora:sync e card social;
- noite (#0E0B22) com o feixe de luz e a logo invertida: páginas de cada skill, com o
  ícone Lucide da skill num quadrado elétrico.
Títulos em Plus Jakarta Sans, corpo em Inter, comando em JetBrains Mono, uma palavra em
marca-texto por peça e grão por cima de tudo. Sem luz de canto, malha de pontos ou serifada.
"""
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

# Contorno do hexágono do símbolo (viewBox 149×149), usado só como campo de cor.
HEX = ("M55.5601 10.8317L10.3203 37.1734C10.0127 37.3525 9.82349 37.6816 9.82349 38.0375L9.82349 90.5091"
       "C9.82349 103.777 16.9281 116.03 28.4435 122.621L73.6663 148.505C73.9739 148.681 74.3516 148.681 "
       "74.6592 148.506L119.965 122.617C131.493 116.029 138.608 103.769 138.608 90.4916L138.608 37.4626"
       "L92.7729 10.8184C81.2688 4.13086 67.0595 4.13593 55.5601 10.8317Z")

FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;600;800'
          '&family=Inter:wght@400;500&family=JetBrains+Mono:wght@500&display=block" rel="stylesheet">')

CSS = """
:root{--noite:#0E0B22;--ultra:#4B0FD6;--el:#6E1DF0;--medio:#9B5CF5;--lilas:#C9A6E8;--nevoa:#EEE9F7;--papel:#F7F5FB}
*{margin:0;box-sizing:border-box}
body{width:__W__px;height:__H__px}
.fx{position:relative;width:__W__px;height:__H__px;overflow:hidden;font-family:Inter,sans-serif;color:var(--papel);--mk:rgba(201,166,232,.5)}
.fx.el{background:var(--el);--mk:rgba(27,20,70,.85)}
.fx.noite{background:var(--noite)}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.grain{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:overlay;opacity:.5;z-index:3;pointer-events:none}
svg.campos{position:absolute;left:0;top:0;z-index:1}
.content{position:absolute;z-index:2;display:flex;flex-direction:column}
.logo{height:28px;width:auto;align-self:flex-start}
.seal{display:inline-flex;align-items:center;gap:10px;align-self:flex-start;padding:7px 15px;border-radius:999px;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.1);font-size:13.5px;font-weight:500}
.seal i{width:5px;height:5px;border-radius:50%;background:var(--papel)}
.noite .seal i{background:var(--lilas)}
h1{font-family:"Plus Jakarta Sans",sans-serif;font-weight:800;letter-spacing:-.045em;line-height:1.02;text-wrap:balance}
h1 .cmd{display:block;font-family:"JetBrains Mono",ui-monospace,monospace;font-weight:500;letter-spacing:-.04em;margin-bottom:6px}
.mk{background-image:linear-gradient(var(--mk),var(--mk));background-repeat:no-repeat;background-size:calc(100% + .16em) .36em;background-position:-.08em 88%;white-space:nowrap;-webkit-box-decoration-break:clone;box-decoration-break:clone}
p.sub{color:var(--nevoa);line-height:1.55}
.noite p.sub{color:#CFC6E6}
.rule{display:flex;justify-content:space-between;border-top:1px solid rgba(247,245,251,.22);padding-top:12px;font-size:12.5px;color:rgba(247,245,251,.72)}
.icone{position:absolute;z-index:2;display:flex;align-items:center;justify-content:center;background:var(--el);border-radius:28px}
"""


def campos(w, h, grande, pequeno):
    """Dois campos do hexágono, cortados pela borda direita (máximo de dois por tela)."""
    (gx, gy, gs), (px, py, ps) = grande, pequeno
    return (f'<svg class="campos" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'<path d="{HEX}" transform="translate({gx} {gy}) scale({gs})" fill="#4B0FD6"/>'
            f'<path d="{HEX}" transform="translate({px} {py}) scale({ps})" fill="#9B5CF5"/></svg>')


def pagina(w, h, sup, corpo, titulo):
    css = CSS.replace("__W__", str(w)).replace("__H__", str(h))
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title>'
            f'<link rel="preconnect" href="https://fonts.googleapis.com">{FONTES}<style>{css}</style></head>'
            f'<body><div class="fx {sup}" id="peca">{corpo}'
            f'<img class="grain" src="{{marca}}/grao.jpg" alt=""></div></body></html>')


def banner_eletrico(selo, titulo, texto, rodape, cmd=None):
    """README: 1280×440, elétrico com campos à direita."""
    w, h = 1280, 440
    cmd_html = f'<span class="cmd" style="font-size:44px">{cmd}</span>' if cmd else ""
    tam = 50 if cmd else 56
    corpo = (campos(w, h, (905, -250, 4.2), (1115, 250, 1.6)) +
             f'<div class="content" style="left:64px;top:52px;bottom:40px;width:1152px">'
             f'<img class="logo" src="{{marca}}/pandora-logo-horizontal-sobre-roxo.svg" alt="Pandora">'
             f'<span class="seal" style="margin-top:30px"><i></i>{selo}</span>'
             f'<h1 style="margin-top:20px;font-size:{tam}px;max-width:760px">{cmd_html}{titulo}</h1>'
             f'<p class="sub" style="margin-top:16px;font-size:17px;max-width:640px">{texto}</p>'
             f'<div class="rule" style="margin-top:auto;width:740px"><span>©2026 Pandora Tech</span><span>{rodape}</span></div>'
             f'</div>')
    return pagina(w, h, "el", corpo, "Banner Pandora Box")


def card_social(selo, titulo, texto, rodape):
    """Open Graph: 1280×640, margem segura de 80px."""
    w, h = 1280, 640
    corpo = (campos(w, h, (860, -330, 5.4), (1090, 380, 2.1)) +
             f'<div class="content" style="left:80px;top:80px;bottom:80px;width:1120px">'
             f'<img class="logo" src="{{marca}}/pandora-logo-horizontal-sobre-roxo.svg" alt="Pandora" style="height:32px">'
             f'<span class="seal" style="margin-top:44px"><i></i>{selo}</span>'
             f'<h1 style="margin-top:24px;font-size:68px;max-width:900px">{titulo}</h1>'
             f'<p class="sub" style="margin-top:20px;font-size:21px;max-width:620px">{texto}</p>'
             f'<div class="rule" style="margin-top:auto;width:720px;font-size:14px"><span>©2026 Pandora Tech</span><span>{rodape}</span></div>'
             f'</div>')
    return pagina(w, h, "el", corpo, "Card social Pandora Box")


def banner_skill(skill, selo, titulo, texto, icone):
    """Página de cada skill: 1280×440, noite com o feixe e o ícone da skill."""
    w, h = 1280, 440
    corpo = ('<img class="bg" src="{marca}/feixe.jpg" alt="" style="object-position:50% 30%">'
             f'<div class="icone" style="right:150px;top:150px;width:120px;height:120px">'
             f'<svg width="60" height="60" viewBox="0 0 24 24" fill="none" stroke="#F7F5FB" stroke-width="2" '
             f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icone}</svg></div>'
             f'<div class="content" style="left:64px;top:52px;bottom:40px;width:1152px">'
             f'<img class="logo" src="{{marca}}/pandora-logo-horizontal-invertida.svg" alt="Pandora">'
             f'<span class="seal" style="margin-top:30px"><i></i>{selo}</span>'
             f'<h1 style="margin-top:20px;font-size:40px;font-weight:600;letter-spacing:-.035em;max-width:760px">'
             f'<span class="cmd" style="font-size:44px">/pandora:{skill}</span>{titulo}</h1>'
             f'<p class="sub" style="margin-top:16px;font-size:17px;max-width:560px">{texto}</p>'
             f'<div class="rule" style="margin-top:auto"><span>©2026 Pandora Tech</span><span>pandora-box/skills/{PASTA.get(skill, 'sync')}/{skill}</span></div>'
             f'</div>')
    return pagina(w, h, "noite", corpo, f"Banner /pandora:{skill}")


# Ícones Lucide 0.460.0 (ISC), traço 2px dentro de quadrado elétrico.
ICONES = {
    "sync-me": '<path d="m16.24 7.76-1.804 5.411a2 2 0 0 1-1.265 1.265L7.76 16.24l1.804-5.411a2 2 0 0 1 1.265-1.265z"/><circle cx="12" cy="12" r="10"/>',
    "sync-docs": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "sync-spec": '<rect width="18" height="7" x="3" y="3" rx="1"/><rect width="9" height="7" x="3" y="14" rx="1"/><rect width="5" height="7" x="16" y="14" rx="1"/>',
    "sync-mva": '<path d="M10 2v7.527a2 2 0 0 1-.211.896L4.72 20.55a1 1 0 0 0 .9 1.45h12.76a1 1 0 0 0 .9-1.45l-5.069-10.127A2 2 0 0 1 14 9.527V2"/><path d="M8.5 2h7"/><path d="M7 16h10"/>',
    "claro": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M13 8H7"/><path d="M17 12H7"/>',
    "syncdb": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
}

# Título com uma palavra em marca-texto (<span class="mk">) e texto de apoio.
SKILLS = {
    "sync-me": {
        "pt": ('Pense a ideia antes de <span class="mk">decidir</span>.', "Uma entrevista que começa pela sua visão e pergunta só o que sustenta essa visão. Sem arquivos, só clareza."),
        "en": ('Think the idea <span class="mk">through</span> first.', "An interview that starts from your vision and only asks what holds it up. No files, just clarity."),
    },
    "sync-docs": {
        "pt": ('Entenda e <span class="mk">registre</span> o projeto.', "Glossário e decisões gravados durante a conversa, prontos para virar spec ou MVA."),
        "en": ('Understand and <span class="mk">record</span> the project.', "Glossary and decisions saved during the conversation, ready to become a spec or an MVA."),
    },
    "sync-spec": {
        "pt": ('A spec para a <span class="mk">IA de código</span>.', "Propósito, acesso, segurança, telas, arquitetura e plano de etapas, para construir com segurança."),
        "en": ('The spec for a <span class="mk">coding AI</span>.', "Purpose, access, security, screens, architecture and a step plan, to build safely."),
    },
    "sync-mva": {
        "pt": ('Teste o <span class="mk">valor</span> antes de construir.', "Prompt com autoteste, documentos de referência e manual para montar o agente no Cowork."),
        "en": ('Test the <span class="mk">value</span> before you build.', "A prompt with self-test, reference documents and a manual to set up the agent in Cowork."),
    },
    "syncdb": {
        "pt": ('Dados de teste sem expor <span class="mk">ninguém</span>.', "Bases sintéticas em CSV ou Markdown, com a mesma estrutura dos dados reais."),
        "en": ('Test data without exposing <span class="mk">anyone</span>.', "Synthetic datasets in CSV or Markdown, with the same structure as the real data."),
    },
    "claro": {
        "pt": ('Um prompt <span class="mk">claro</span>, conversando.', "Uma pergunta por vez, com o progresso e o que falta à vista. No fim, o prompt pronto para colar num chat novo."),
        "en": ('A <span class="mk">clear</span> prompt, by talking.', "One question at a time, with progress and what is missing in view. At the end, a prompt ready for a new chat."),
    },
}

# Família de cada skill, para o selo do banner. Sem entrada: /pandora:sync.
FAMILIA = {"claro": "/pandora:prompt"}
PASTA = {"claro": "prompt"}

REPO = "github.com/Pandora-Tech-LTDA/pandora-box"

# arquivo HTML -> (html, arquivo de saída relativo a assets/, largura, altura)
PECAS = {
    "banner.html": (banner_eletrico("Pandora Box · conhecimento aberto",
                                    'Abra a caixa.<br>O conhecimento <span class="mk">se espalha</span>.',
                                    "Skills, MCPs, guias e prompts para qualquer pessoa usar. O que fica guardado é a esperança de que mais gente abra também.",
                                    REPO), "banner.png", 1280, 440),
    "banner-en.html": (banner_eletrico("Pandora Box · open knowledge",
                                       'Open the box.<br>Let knowledge <span class="mk">spread</span>.',
                                       "Skills, MCPs, guides and prompts for anyone to use. What stays inside is the hope that more people will open it too.",
                                       REPO), "banner-en.png", 1280, 440),
    "banner-sync.html": (banner_eletrico("Pandora Box · Skills para o Claude",
                                         'A IA pergunta. Você <span class="mk">decide</span>.',
                                         "Uma família de skills que entrevista você sobre o seu projeto até haver entendimento compartilhado e, no fim, entrega a spec ou o MVA do projeto.",
                                         "pandora-box/skills/sync", cmd="/pandora:sync"), "banner-sync.png", 1280, 440),
    "banner-sync-en.html": (banner_eletrico("Pandora Box · Skills for Claude",
                                            'The AI asks. You <span class="mk">decide</span>.',
                                            "A family of skills that interviews you about your project until you share the same understanding, then delivers your project's spec or MVA.",
                                            "pandora-box/skills/sync", cmd="/pandora:sync"), "banner-sync-en.png", 1280, 440),
    "social-card.html": (card_social("Pandora Box · conhecimento aberto",
                                     'Abra a caixa.<br>O conhecimento <span class="mk">se espalha</span>.',
                                     "Skills, MCPs, guias e prompts para trabalhar com IA com critério.",
                                     REPO), "social-preview.png", 1280, 640),
}
for skill in SKILLS:
    for lang in ("pt", "en"):
        titulo, texto = SKILLS[skill][lang]
        PECAS[f"skills/{skill}-{lang}.html"] = (banner_skill(skill, f"{FAMILIA.get(skill, '/pandora:sync')} · Pandora Box", titulo, texto, ICONES[skill]),
                                                f"banners/{skill}-{lang}.webp", 1280, 440)

if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "skills"), exist_ok=True)
    for nome, (html, _saida, _w, _h) in PECAS.items():
        marca = "../marca" if nome.startswith("skills/") else "marca"
        with open(os.path.join(AQUI, nome), "w", encoding="utf-8") as f:
            f.write(html.replace("{marca}", marca))
    with open(os.path.join(AQUI, "pecas.tsv"), "w", encoding="utf-8") as f:
        for nome, (_html, saida, w, h) in PECAS.items():
            f.write(f"{nome}\t{saida}\t{w}\t{h}\n")
    print(f"{len(PECAS)} peças")
