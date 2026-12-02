"""Monta en/procedimentos.html e es/procedimentos.html a partir da página em português.

Usa a tabela de tradução de tools/i18n/procedimentos.<idioma>.json ({texto em português: tradução}).
Para criar ou ampliar a tabela a partir de uma lista traduzida (mesma ordem da lista de textos a traduzir):
  python tools/traduzir_procedimentos.py --tabela en <lista_pt.json> <lista_traduzida.json>
Para montar as páginas (depois rode os scripts de tools/ na ordem do README):
  python tools/traduzir_procedimentos.py
"""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
TAB = os.path.join(RAIZ, 'tools', 'i18n')
BASE = 'https://vdse.aboutdigital.com.br'
LANG = {'en': ('en', 'en_US', 'EN'), 'es': ('es-419', 'es_LA', 'ES')}

def tabela(lg):
    p = os.path.join(TAB, f'procedimentos.{lg}.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

def hreflang():
    return (f'<link rel="alternate" hreflang="pt-BR" href="{BASE}/procedimentos.html">\n'
            f'<link rel="alternate" hreflang="en" href="{BASE}/en/procedimentos.html">\n'
            f'<link rel="alternate" hreflang="es-419" href="{BASE}/es/procedimentos.html">\n'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}/procedimentos.html">\n')

def seletor(atual, rotulo):
    itens = [('pt-BR', 'PT', f'{BASE}/procedimentos.html'), ('en', 'EN', f'{BASE}/en/procedimentos.html'), ('es-419', 'ES', f'{BASE}/es/procedimentos.html')]
    return (f'<nav class="lsw" aria-label="{rotulo}">' + ''.join(
        f'<a class="lswl" href="{u}" hreflang="{h}" lang="{h}"' + (' aria-current="true"' if h == atual else '') + f'>{t}</a>' for h, t, u in itens) + '</nav>')

def ajustar_idiomas(s, atual, rotulo_lsw):
    s = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+', lambda _: hreflang(), s, count=1)
    s = re.sub(r'<nav class="lsw" aria-label="([^"]*)">.*?</nav>', lambda m: seletor(atual, rotulo_lsw or m.group(1)), s, count=1, flags=re.S)
    return s

def montar(lg):
    tab = tabela(lg)
    s = i18n.tirar_injetados(open(os.path.join(SITE, 'procedimentos.html'), encoding='utf-8').read())
    faltam = [t for t in dict.fromkeys(i18n.extrair(s)) if t not in tab]
    s = i18n.aplicar(s, tab)
    h, loc, _ = LANG[lg]
    s = s.replace('<html lang="pt-BR">', f'<html lang="{h}">', 1)
    s = s.replace('<meta property="og:locale" content="pt_BR">', f'<meta property="og:locale" content="{loc}">', 1)
    s = ajustar_idiomas(s, h, tab.get('Idioma'))
    # busca: entradas das três partes no idioma (da página inicial do idioma) + entradas dos Procedimentos traduzidas
    base_idx = open(os.path.join(SITE, lg, 'index.html'), encoding='utf-8').read()
    outras = [x for x in json.loads(re.search(r'/\*IDX\*/(.*?)/\*IDX\*/', base_idx, re.S).group(1)) if x[0] < 3 and not str(x[1]).startswith('caso-')]
    m = re.search(r'/\*IDX\*/(.*?)/\*IDX\*/', s, re.S)
    pt_idx = json.loads(open(os.path.join(SITE, 'procedimentos.html'), encoding='utf-8').read().split('/*IDX*/')[1])
    proc = [[x[0], x[1], tab.get(x[2], x[2]), tab.get(x[3], x[3]), tab.get(x[4], x[4])] for x in pt_idx if x[0] == 3 and not str(x[1]).startswith('caso-')]
    s = s[:m.start(1)] + json.dumps(outras + proc, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
    destino = os.path.join(SITE, lg, 'procedimentos.html')
    open(destino, 'w', encoding='utf-8', newline='').write(s)
    print('ok', lg + '/procedimentos.html', '| textos sem tradução:', len(faltam), faltam[:5])

def pt_idiomas():
    """Na página em português: hreflang e seletor de idioma apontam para as versões traduzidas."""
    p = os.path.join(SITE, 'procedimentos.html')
    s = open(p, encoding='utf-8', newline='').read()
    s2 = ajustar_idiomas(s, 'pt-BR', None)
    if s2 != s:
        open(p, 'w', encoding='utf-8', newline='').write(s2)
    print('ok procedimentos.html (idiomas)')

if __name__ == '__main__':
    if '--tabela' in sys.argv:
        i = sys.argv.index('--tabela'); lg, a, b = sys.argv[i + 1:i + 4]
        pt, tr = json.load(open(a, encoding='utf-8')), json.load(open(b, encoding='utf-8'))
        assert len(pt) == len(tr), 'listas de tamanhos diferentes'
        tab = tabela(lg); tab.update({x: y for x, y in zip(pt, tr)})
        tm = os.path.join(os.path.dirname(a), f'tm_{lg}.json')
        if os.path.exists(tm):
            for x, y in json.load(open(tm, encoding='utf-8')).items():
                tab.setdefault(x, y)
        os.makedirs(TAB, exist_ok=True)
        json.dump(tab, open(os.path.join(TAB, f'procedimentos.{lg}.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
        print('tabela', lg, len(tab), 'entradas')
    else:
        for lg in LANG:
            if tabela(lg):
                montar(lg)
        pt_idiomas()
