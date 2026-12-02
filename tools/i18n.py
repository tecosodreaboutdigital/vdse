"""Tradução das páginas do VDSE por tabela de textos (base comum para EN e ES).

As páginas são exportadas do Claude Design com a mesma estrutura em todos os idiomas: só os textos
mudam. Este módulo extrai, de uma página, os textos traduzíveis (título e metas do <head>, texto e
atributos do template e cadeias de texto do script do componente), aplica uma tabela de tradução e
retira os blocos que os scripts de tools/ injetam depois da exportação (eles são reinjetados no idioma
certo). Também monta uma memória de tradução alinhando páginas que já existem nos três idiomas.
"""
import re, json

R_STR = re.compile(r'"((?:[^"\\\n]|\\.)*)"')
LETRA = re.compile(r'[A-Za-zÀ-ÿ]')

def tirar_injetados(s):
    """Retira o que tools/ injeta depois da exportação do Claude Design."""
    s = re.sub(r'<!-- endereco canonico e dados estruturados.*?</script>\n', '', s, flags=re.S)
    for pad in [r'<meta name="twitter:card" content="[^"]*">\n', r'<meta property="og:(?:url|image|image:type|image:width|image:height|image:alt|locale:alternate)" content="[^"]*">\n',
                r'<link rel="canonical" href="[^"]*">\n', r'<link rel="license" href="[^"]*">\n',
                r'<style id="vdse-refm-css">.*?</style>\n', r'<script id="vdse-refm-js">.*?</script>\n',
                r'<style id="vdse-popdl-css">.*?</style>\n', r'<script id="vdse-foco-js">.*?</script>\n',
                r'<script id="vdse-ancoras-js">.*?</script>\n', r'<style id="vdse-fe-css">.*?</style>\n<style id="fe-estado"></style>\n',
                r'<script id="vdse-fe-js">.*?</script>\n', r'<section id="faca-evite".*?</section>\n\n',
                r'<div class="fe-rel" data-ferel="[^"]+">.*?</ul><a [^>]*>[^<]*</a></div>',
                r'<div class="popdl" data-popdl="[^"]+">.*?</div>', r'<div class="pkg" data-pkg>.*?</div>',
                r'<div class="refm" data-refm>.*?</div></nav></div>\n']:
        s = re.sub(pad, '', s, flags=re.S)
    return s

def _texto_ok(t):
    t = t.strip()
    if not t or not LETRA.search(t):
        return False
    if re.fullmatch(r'[a-z0-9_.:/#-]+', t):          # ids, classes, caminhos
        return False
    if re.search(r'(^|[;\s])[a-z-]+:\s*[^;]*;|#[0-9A-Fa-f]{3,6}\b|\d+px|^https?://|=>|\{\{', t):  # CSS, cores, URLs, código
        return False
    return True

def partes(s):
    """Divide a página em (head e template, script do componente, resto)."""
    m = re.search(r'<script>\s*const VDSE_IDX', s)
    assert m, 'script do componente não encontrado'
    i = m.start()
    j = s.find('</script>', i) + len('</script>')
    return s[:i], s[i:j], s[j:]

def _html_ok(t):
    t = t.strip()
    return bool(t) and bool(LETRA.search(t)) and '{{' not in t

def extrair(s):
    """Lista ordenada (com repetições) dos textos traduzíveis da página."""
    html_, comp, resto = partes(s)
    out = []
    head, corpo = html_.split('</head>', 1)
    for m in re.finditer(r'<title>([^<]*)</title>', head):
        out.append(m.group(1))
    for m in re.finditer(r'<meta (?:name|property)="(?:description|og:title|og:description|og:site_name|author)" content="([^"]*)"', head):
        out.append(m.group(1))
    corpo_sem = re.sub(r'<script.*?</script>|<style.*?</style>', lambda m: ' ' * len(m.group(0)), corpo, flags=re.S)
    for m in re.finditer(r'>([^<>]+)<|\s(?:aria-label|title|placeholder|alt)="([^"{}]+)"', corpo_sem):
        t = m.group(1) if m.group(1) is not None else m.group(2)
        if _html_ok(t):
            out.append(t.strip() if m.group(1) is not None else t)
    codigo = re.sub(r'/\*IDX\*/.*?/\*IDX\*/', '', comp, flags=re.S)
    codigo = re.sub(r'<style.*?</style>', '', codigo, flags=re.S)
    for m in R_STR.finditer(codigo):
        if _texto_ok(m.group(1)):
            out.append(m.group(1))
    return out

def memoria(pares_de_paginas):
    """Alinha páginas PT/destino de mesma estrutura e devolve {texto_pt: texto_destino}."""
    tm = {}
    for pt, dest in pares_de_paginas:
        a, b = extrair(pt), extrair(dest)
        if len(a) != len(b):
            continue
        for x, y in zip(a, b):
            if x != y:
                tm.setdefault(x, y)
    return tm

def aplicar(s, tab):
    """Aplica a tabela {pt: destino} nos mesmos lugares de onde extrair() tira os textos."""
    html_, comp, resto = partes(s)
    head, corpo = html_.split('</head>', 1)
    def t_head(m):
        return m.group(0).replace(m.group(1), tab.get(m.group(1), m.group(1)))
    head = re.sub(r'<title>([^<]*)</title>', t_head, head)
    head = re.sub(r'<meta (?:name|property)="(?:description|og:title|og:description|og:site_name|author)" content="([^"]*)"', t_head, head)
    blocos = re.split(r'(<script.*?</script>|<style.*?</style>)', corpo, flags=re.S)
    for k in range(0, len(blocos), 2):
        def t_txt(m):
            if m.group(1) is not None:
                bruto = m.group(1); nucleo = bruto.strip()
                if nucleo in tab:
                    return '>' + bruto.replace(nucleo, tab[nucleo]) + '<'
                return m.group(0)
            v = m.group(3)
            return m.group(0).replace(v, tab.get(v, v)) if v in tab else m.group(0)
        blocos[k] = re.sub(r'>([^<>]+)<|(\s(?:aria-label|title|placeholder|alt)=")([^"{}]+)(?=")', t_txt, blocos[k])
    corpo = ''.join(blocos)
    m = re.search(r'/\*IDX\*/.*?/\*IDX\*/', comp, flags=re.S)
    a, idx, b = (comp[:m.start()], m.group(0), comp[m.end():]) if m else (comp, '', '')
    def js(v):  # a tradução entra numa cadeia JavaScript entre aspas: quebras de linha e aspas escapadas
        v = v.replace('\r\n', '\n').replace('\n', '\\n')
        return re.sub(r'(?<!\\)"', '\\"', v)
    tr = lambda mm: '"' + (js(tab[mm.group(1)]) if mm.group(1) in tab else mm.group(1)) + '"'
    comp = R_STR.sub(tr, a) + idx + R_STR.sub(tr, b)
    return head + '</head>' + corpo + comp + resto
