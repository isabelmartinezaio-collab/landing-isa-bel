import re, json, sys
OUT = sys.argv[1]
U = "https://isabelmz.digital/wp-content/uploads/2026/12/"
repl = {
 'src="img/logo-isa-bel.png"': f'src="{U}logo-isa-bel.png"',
 'src="img/isabel-hero.webp"': f'src="{U}isabel-hero.webp"',
 'src="img/isabel-222242.jpg"': f'src="{U}isabel-documentacion.jpg"',
 'src="img/isabel-telefono.webp"': f'src="{U}isabel-telefono.webp"',
 'href="index.html"': 'href="/"',
 'href="asistencia-virtual.html"': 'href="/asistencia-virtual/"',
 'href="aviso-legal.html"': 'href="/aviso-legal/"',
 'href="privacidad.html"': 'href="/politica-de-privacidad/"',
}
WPRESET = """
/* Ajustes para WordPress: la página ocupa todo el ancho y el tema no interfiere */
html,body{margin:0!important;padding:0!important}
.wp-site-blocks{padding:0!important;margin:0!important}
.wp-site-blocks>*,.wp-block-post-content,.wp-block-post-content>*{margin-block-start:0!important;margin-block-end:0!important;max-width:none!important}
.wp-block-post-content{padding:0!important}
.ib-page a{text-decoration:none}
.ib-page h1,.ib-page h2,.ib-page h3,.ib-page h4{letter-spacing:normal}
"""
res = {}
for f in ["index.html","asistencia-virtual.html"]:
    s = open(f, encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="(.*?)"', s, re.S).group(1)
    style = re.search(r"<style>(.*?)</style>", s, re.S).group(1)
    body = re.search(r"<body[^>]*>(.*)</body>", s, re.S).group(1).strip()
    for a,b in repl.items():
        body = body.replace(a,b)
    left = re.findall(r'(?:src|href)="(?:img/|[a-z-]+\.html)[^"]*"', body)
    assert not left, (f,left)
    fonts = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alex+Brush&family=Questrial&display=swap" rel="stylesheet">'
    html = f'{fonts}\n<style>{style}\n{WPRESET}</style>\n<div class="ib-page">\n{body}\n</div>'
    # quitar líneas en blanco (el analizador de bloques las tolera, pero así queda limpio)
    html = re.sub(r"\n\s*\n", "\n", html)
    block = f"<!-- wp:html -->\n{html}\n<!-- /wp:html -->"
    res[f] = {"title":title,"desc":desc,"content":block}
    open(f"{OUT}/{f}.block.html","w",encoding="utf-8").write(block)
json.dump({k:{"title":v["title"],"desc":v["desc"],"len":len(v["content"])} for k,v in res.items()}, sys.stdout, ensure_ascii=False, indent=1)
