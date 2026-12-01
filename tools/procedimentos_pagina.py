"""Licença CC BY-NC 4.0 e botões de download na página dos Procedimentos. Idempotente.

1. Texto (site e fonte do Claude Design): toda a parte Procedimentos (página, POPs, modelos e
   arquivos para download) passa a CC BY-NC 4.0, com aviso no topo, na seção Modelos e no rodapé.
2. Só no site: <link rel="license">, "license" no JSON-LD, botões "Baixar este POP" (Markdown e PDF)
   em cada POP e o pacote completo (.zip). Rode depois de tools/gerar_pops.py, que gera os arquivos.
Uso: python tools/procedimentos_pagina.py
"""
import os, re, json

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site', 'procedimentos.html')
FONTE = os.path.join(RAIZ, 'fonte-claude-design', 'Procedimentos.dc.html')
DL = os.path.join(RAIZ, 'site', 'procedimentos', 'downloads')
LIC = 'https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br'
VERSAO = '1.4'
POPS = [('pop-ambientes', 1, 'Ambientes'), ('pop-codificacao', 2, 'Codificacao-e-revisao'), ('pop-mudancas', 3, 'Gestao-de-mudancas'),
        ('pop-pipeline', 4, 'Pipeline-de-CI-CD'), ('pop-release', 5, 'Release-e-reversao'), ('pop-fluxo', 6, 'Fluxo-upstream-e-downstream')]
ZIP = f'VDSE-Procedimentos-v{VERSAO}-pt-BR.zip'

TEXTO = [
    (r'<p (style="[^"]*")><b>Licença dos modelos\.</b> Os modelos desta seção são licenciados sob Creative Commons Atribuição 4\.0 '
     r'Internacional \(CC BY 4\.0\)(<a class="cite"[^>]*>\[\d+\]</a>): podem ser copiados e adaptados, inclusive para uso comercial, '
     r'com crédito ao autor, link para a licença e indicação das alterações\. O restante do VDSE mantém todos os direitos reservados\.',
     r'<p id="licenca" \1><b>Licença.</b> Toda a parte Procedimentos (o texto desta página, os seis POPs, os modelos e os arquivos '
     r'para download em Markdown e PDF) é licenciada sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0)\2: '
     r'pode ser copiada, adaptada e compartilhada para fins não comerciais, com crédito ao autor, link para a licença e indicação '
     r'das alterações. Para uso comercial, fale com o autor. O Framework, o Playbook e a Escala de maturidade mantêm todos os direitos reservados.'),
    (re.escape('Licenciado sob CC BY 4.0: https://creativecommons.org/licenses/by/4.0/deed.pt-br'),
     'Licenciado sob CC BY-NC 4.0 (uso não comercial): ' + LIC),
    (re.escape('Atribuição 4.0 Internacional (CC BY 4.0)'), 'Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0)'),
    (re.escape('https://creativecommons.org/licenses/by/4.0/deed.pt-br'), LIC),
    (re.escape('Modelos licenciados sob CC BY 4.0.'),
     f'Toda a parte Procedimentos, com os POPs e os modelos, é licenciada sob <a href="{LIC}" rel="license" style="color: #A9541F">CC BY-NC 4.0</a>.'),
    (re.escape('© 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Todos os direitos reservados.'),
     '© 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Procedimentos licenciados sob CC BY-NC 4.0; demais partes do VDSE com todos os direitos reservados.'),
]
AVISO_TOPO = (f'<p data-lic-topo style="margin: 0; font-size: 14.5px; line-height: 1.6; color: #3B4045"><b>Licença '
              f'<a href="{LIC}" rel="license" style="color: #A9541F">CC BY-NC 4.0</a>.</b> Os procedimentos, os POPs e os modelos desta '
              'página podem ser copiados, adaptados e compartilhados para fins não comerciais, com crédito ao autor. '
              '<a href="#licenca" style="color: #A9541F">Detalhes da licença</a></p>')

CSS = """<style id="vdse-popdl-css">
.popdl{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px}
.popdl .rot{font-size:12px;font-weight:600;letter-spacing:.07em;color:#686C6F;margin-right:2px}
.dlb{display:inline-flex;align-items:center;gap:7px;min-height:40px;padding:0 15px;border-radius:999px;background:#ECE8E1;color:#24282C;text-decoration:none;font:600 13.5px/1 'Inter',Arial,sans-serif;white-space:nowrap;transition:background .2s,color .2s}
.dlb:hover,.dlb:focus-visible{background:#24282C;color:#FFFFFF}
.dlb small{font-weight:500;opacity:.7}
.dlb svg{flex:none}
.popdl .lic{font-size:12.5px;color:#686C6F}
.popdl .lic a{color:#686C6F}
.pkg{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 18px;background:#F6F4F0;border-radius:12px;padding:16px 18px}
.pkg p{margin:0;font-size:15px;line-height:1.6;color:#3B4045;max-width:620px}
</style>
"""
SETA = ('<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v8.5M4.5 7.2 8 10.7l3.5-3.5M3 13.5h10" '
        'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def kb(nome):
    t = os.path.getsize(os.path.join(DL, nome))
    return f'{t / 1048576:.1f} MB'.replace('.', ',') if t >= 1048576 else f'{max(1, round(t / 1024))} KB'

def barra(pid, n, slug):
    base = f'VDSE-POP-{n:02d}-{slug}-v{VERSAO}'
    md, pdf = base + '.md', base + '.pdf'
    return (f'<div class="popdl" data-popdl="{pid}"><span class="rot">BAIXAR ESTE POP</span>'
            f'<a class="dlb" href="procedimentos/downloads/{md}" download="{md}" type="text/markdown">{SETA}Markdown <small>.md · {kb(md)}</small></a>'
            f'<a class="dlb" href="procedimentos/downloads/{pdf}" download="{pdf}" type="application/pdf">{SETA}PDF <small>{kb(pdf)}</small></a>'
            f'<span class="lic">Modelo editável, com controle do documento, histórico de revisões e aprovação. '
            f'<a href="{LIC}" rel="license">CC BY-NC 4.0</a></span></div>\n')

def pacote():
    return (f'<div class="pkg" data-pkg><p><b>Pacote completo.</b> Os seis POPs em Markdown e PDF e os oito modelos, organizados em pastas, '
            f'num arquivo .zip. Licença <a href="{LIC}" rel="license" style="color: #A9541F">CC BY-NC 4.0</a>.</p>'
            f'<a class="dlb" href="procedimentos/downloads/{ZIP}" download="{ZIP}" type="application/zip">{SETA}Baixar o pacote <small>.zip · {kb(ZIP)}</small></a></div>\n')

def texto(s):
    for a, b in TEXTO:
        s = re.sub(a, b, s)
    if 'data-lic-topo' not in s:  # aviso no topo, logo depois do parágrafo de abertura
        i = s.find('>Seis procedimentos, um por processo')
        j = s.find('</p>', i) + len('</p>')
        s = s[:j] + '\n' + AVISO_TOPO + s[j:]
    return s

def site(s):
    s = re.sub(r'<style id="vdse-popdl-css">.*?</style>\n', '', s, flags=re.S)
    # os blocos injetados não têm div interno: a remoção vai até o primeiro </div>, sem tocar no resto
    s = re.sub(r'<div class="popdl" data-popdl="[^"]+">.*?</div>', '', s, flags=re.S)
    s = re.sub(r'<div class="pkg" data-pkg>.*?</div>', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    if 'rel="license"' not in s.split('</head>')[0]:
        s = s.replace('<link rel="canonical"', f'<link rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/">\n<link rel="canonical"', 1)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s)
    ld = json.loads(m.group(1))
    ld['license'] = 'https://creativecommons.org/licenses/by-nc/4.0/'
    ld['copyrightNotice'] = 'Procedimentos do VDSE licenciados sob CC BY-NC 4.0. Framework, Playbook e Escala de maturidade com todos os direitos reservados.'
    s = s[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + s[m.end(1):]
    for pid, n, slug in POPS:
        i = s.find(f'<article id="{pid}"')
        j = s.find('Ver a dimensão na escala ↗</a></div>', i)
        assert i > 0 and j > 0, pid
        j += len('Ver a dimensão na escala ↗</a></div>')
        s = s[:j] + barra(pid, n, slug).rstrip('\n') + s[j:]
    i = s.find('>Cada procedimento segue a mesma estrutura')
    j = s.find('</p>', i) + len('</p>')
    s = s[:j] + pacote().rstrip('\n') + s[j:]
    i = s.find('<p id="licenca"')
    j = s.find('</p>', i) + len('</p>')
    s = s[:j] + pacote().rstrip('\n') + s[j:]
    return s

for caminho, extra in ((SITE, True), (FONTE, False)):
    s0 = open(caminho, encoding='utf-8', newline='').read()
    s = texto(s0)
    if extra:
        s = site(s)
    open(caminho, 'w', encoding='utf-8', newline='').write(s)
    print(os.path.relpath(caminho, RAIZ), 'alterado' if s != s0 else 'sem mudança',
          '| CC BY 4.0 restantes:', len(re.findall(r'CC BY 4\.0|licenses/by/4\.0', s)))
