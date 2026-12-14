"""Identidade visual Salário Organizado (fonte única do motor de vídeo)."""
HANDLE = "salario.organizado"
BRAND = "Salário Organizado"
SITE = "salarioorganizado.netlify.app"
TIMEZONE = "America/Sao_Paulo"

BG = "#f6f8f7"; INK = "#14231f"; MUTED = "#56675f"; LINE = "#dbe4e0"
GREEN = "#0f7a5c"; DEEP = "#0b5d46"; MINT = "#e1f2ec"; MINT2 = "#8ccfb9"
WARM = "#b5651d"; WARM_SOFT = "#fbebdd"; RED = "#c0392b"; RED_SOFT = "#fdecea"; YELLOW = "#ffe08a"

FONTS_LINK = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:'
              'opsz,wght@12..96,600;12..96,800&family=Source+Sans+3:wght@400;600;700&family=JetBrains+Mono:wght@500;700&display=swap">')

LOGO_SVG = ('<svg viewBox="0 0 18 18"><g fill="{fg}"><rect x="2" y="1" width="14" height="3" rx="1"/><rect x="2" y="1" width="3" height="8" rx="1"/>'
            '<rect x="2" y="7.5" width="14" height="3" rx="1"/><rect x="13" y="7.5" width="3" height="9" rx="1"/><rect x="2" y="14" width="11" height="3" rx="1"/></g>'
            '<rect x="13" y="14" width="3" height="3" rx="1" fill="#e9a35a"/></svg>')

# Chamada final por plataforma (texto na tela, narração).
CTA = {
    "ig": {"kw": "PLANILHA", "line": "Comenta <b>PLANILHA</b> que eu te mando a grátis no direct.",
           "say": "Comenta planilha aqui embaixo que eu te mando a minha grátis no direct."},
    # TikTok: sem resposta automática (conta pessoal) e sem link clicável (só com 1.000 seguidores).
    # CTA (Eduardo, 15/11): 1º seguir (meta 1.000 seguidores libera link na bio), 2º "tira print" do endereço na tela. Nunca "comenta PLANILHA".
    "tt": {"kw": "SEGUE AQUI", "line": "E tira print: planilha grátis em<br><b class=\"url\">salarioorganizado.netlify.app/mini</b>",
           "say": "Segue o perfil para ver o próximo. E tira print: o endereço da planilha grátis está aqui."},
    "yt": {"kw": "LINK NO PERFIL", "line": "A planilha grátis está no <b>link do perfil</b>.",
           "say": "A planilha grátis está no link do perfil. Se inscreve para o próximo."},
}

# CTA de VENDA (laudo 11/12/2026, regra "3 dá, 1 pede"): usado quando o spec tem "venda": true.
# Mostra a Planilha completa (R$ 27) e o endereço da página de vendas. Só promete o que acontece:
# IG = Zorcha manda a grátis no direct (a /mini tem o botão da completa); TT = endereço na tela (sem link clicável);
# YT = link do perfil leva à /mini, que leva à completa.
CTA_VENDA = {
    "ig": {"kw": "PLANILHA", "line": "Comenta <b>PLANILHA</b>: te mando a grátis no direct.<br>A completa: <b class=\"url\">salarioorganizado.netlify.app</b>",
           "say": "Comenta planilha que eu te mando a grátis no direct. A completa está no site da tela."},
    "tt": {"kw": "TIRA PRINT", "line": "Planilha completa, R$ 27:<br><b class=\"url\">salarioorganizado.netlify.app</b>",
           "say": "Tira print: o endereço da planilha completa está aqui. E segue o perfil."},
    "yt": {"kw": "LINK NO PERFIL", "line": "No <b>link do perfil</b>: comece pela grátis e veja a completa.",
           "say": "No link do perfil você começa pela grátis e vê a completa."},
}
