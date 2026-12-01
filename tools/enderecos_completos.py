"""Troca os links de idioma (hreflang e seletor PT·EN·ES) por enderecos completos e
acrescenta canonical, og:url, og:locale:alternate, og:image (site/og-vdse.jpg, a mesma
imagem de compartilhamento em todas as paginas) e JSON-LD no <head>. Idempotente."""
import sys, os, re, json, posixpath, html
BASE = 'https://vdse.aboutdigital.com.br'
root = sys.argv[1]
PAGES = ['index.html','playbook.html','maturidade.html']
ALT = {'': 'VDSE · Value-Driven Software Engineering, de Fernando “Teco” Sodré · About Digital: duas curvas que se cruzam sobre fundo escuro.',
       'en/': 'VDSE · Value-Driven Software Engineering, by Fernando “Teco” Sodré · About Digital: two crossing curves on a dark background.',
       'es/': 'VDSE · Value-Driven Software Engineering, de Fernando “Teco” Sodré · About Digital: dos curvas que se cruzan sobre fondo oscuro.'}
DIRS = {'': ('pt-BR','pt_BR'), 'en/': ('en','en_US'), 'es/': ('es-419','es_LA')}
def url(rel):  # rel: caminho a partir da raiz do site
    rel = rel.lstrip('/')
    if rel.endswith('index.html'): rel = rel[:-len('index.html')]
    return BASE + '/' + rel
for d,(lang,loc) in DIRS.items():
    for p in PAGES:
        path = os.path.join(root, d, p)
        s = open(path, encoding='utf-8', newline='').read()
        def absol(m):
            href = m.group(2)
            if href.startswith('http'): return m.group(0)
            return m.group(1) + url(posixpath.normpath(posixpath.join(d or '.', href))) + m.group(3)
        n0 = s
        s = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href=")([^"]+)(")', absol, s)
        s = re.sub(r'(<a class="lswl" href=")([^"#]+)(")', absol, s)
        assert s.count(BASE) - n0.count(BASE) in (0, 7), (path, s.count(BASE) - n0.count(BASE))
        me = url(d + p)
        title = html.unescape(re.search(r'<title>([^<]*)</title>', s).group(1))
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
        ld = {"@context":"https://schema.org","@type":"WebPage","@id":me+"#pagina","url":me,"name":title,
              "description":desc,"inLanguage":lang,
              "isPartOf":{"@type":"WebSite","@id":BASE+"/#site","name":"VDSE · Value-Driven Software Engineering","url":BASE+"/"},
              "author":{"@type":"Person","name":"Fernando “Teco” Sodré","url":"https://tecofernandosodre.substack.com",
                        "sameAs":["https://tecofernandosodre.substack.com"]},
              "publisher":{"@type":"Organization","name":"About Digital Inovação em Negócios"},
              "copyrightYear":2026,"copyrightHolder":{"@type":"Person","name":"Fernando “Teco” Sodré"},
              "version":"1.3"}
        
        others = [l for dd,(_,l) in DIRS.items() if dd != d]
        bloco = ('<!-- endereco canonico e dados estruturados (publicacao em vdse.aboutdigital.com.br) -->\n'
                 f'<link rel="canonical" href="{me}">\n<meta property="og:url" content="{me}">\n'
                 + ''.join(f'<meta property="og:locale:alternate" content="{l}">\n' for l in others)
                 + '<meta name="twitter:card" content="summary">\n'
                 + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')
        if 'rel="canonical"' not in s:
            ultimo = [m.end() for m in re.finditer(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', s)][-1]
            s = s[:ultimo] + bloco + s[ultimo:]
        if 'property="og:image"' not in s:
            img = ('<meta name="twitter:card" content="summary_large_image">\n'
                   f'<meta property="og:image" content="{BASE}/og-vdse.jpg">\n'
                   '<meta property="og:image:type" content="image/jpeg">\n'
                   '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                   f'<meta property="og:image:alt" content="{html.escape(ALT[d])}">\n')
            antigo = '<meta name="twitter:card" content="summary">\n'
            assert s.count(antigo) == 1, path
            s = s.replace(antigo, img)
        open(path, 'w', encoding='utf-8', newline='').write(s)
        print('ok', d+p, '->', me)
