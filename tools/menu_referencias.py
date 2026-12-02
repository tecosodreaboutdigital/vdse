"""Junta Glossário e Fontes num submenu do menu superior (botão com ícone de livro).

Tira os dois itens da lista `nav` de cada página e põe, logo depois do menu de seções,
um botão que abre os dois links: ao passar o mouse (computador) ou ao tocar (celular).
Idempotente: pode rodar de novo depois de uma nova exportação do Claude Design.
Uso: python tools/menu_referencias.py site
"""
import sys, os, re

root = sys.argv[1]
PAGES = ['index.html', 'playbook.html', 'maturidade.html']
SO_PT = ['procedimentos.html']  # Procedimentos: nos três idiomas desde dezembro de 2026
CONJ = {'': 'e', 'en/': 'and', 'es/': 'y'}
MARCA = 'data-refm'

CSS = """<style id="vdse-refm-css">
.refm{position:relative;flex:none;display:inline-flex}
.refb{display:inline-flex;align-items:center;gap:5px;padding:8px 9px;border-radius:6px;background:transparent;color:#24282C;min-height:38px}
.refb:hover,.refb:focus-visible,.ref-open .refb{background:#ECE8E1}
.refb.on{background:#24282C;color:#FFFFFF}
.refb svg{display:block}
.refp{display:none;position:absolute;top:100%;right:0;z-index:60;padding-top:6px}
.refp div{background:#FFFFFF;border:1px solid #DDD8CF;border-radius:8px;box-shadow:0 10px 28px rgba(36,40,44,.14);padding:6px;min-width:176px;display:flex;flex-direction:column;gap:2px}
.refp a{display:flex;align-items:center;min-height:42px;padding:0 12px;border-radius:6px;color:#3B4045;text-decoration:none;font:500 14px/1.2 'Inter',Arial,sans-serif;white-space:nowrap}
.refp a:hover,.refp a:focus-visible{background:#ECE8E1;color:#24282C}
.refp a.on{background:#24282C;color:#FFFFFF;font-weight:600}
.ref-open .refp{display:block}
@media (hover:hover){.refm:hover .refp,.refm:focus-within .refp{display:block}}
@media (max-width:820px){.refm{order:1;margin-left:auto}.refm ~ .sbtn{margin-left:0!important}.refb{background:#ECE8E1;padding:8px 11px}}
</style>
"""

JS = """<script id="vdse-refm-js">
(function(){var H=document.documentElement;
function btn(){return document.querySelector('[data-refm] > button');}
function set(o){H.classList.toggle('ref-open',o);var b=btn();if(b)b.setAttribute('aria-expanded',o?'true':'false');}
document.addEventListener('click',function(e){var t=e.target;if(!t||!t.closest)return;
if(t.closest('[data-refm] > button')){e.preventDefault();set(!H.classList.contains('ref-open'));return;}
if(t.closest('[data-refm] a')){set(false);var b=btn();if(b)b.blur();return;}
if(!t.closest('[data-refm]'))set(false);},true);
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&H.classList.contains('ref-open')){set(false);var b=btn();if(b)b.focus();}});
})();
</script>
"""

LIVRO = ('<svg width="17" height="17" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 4.3C6.6 3.1 4.6 2.7 1.8 2.9v9.5c2.8-.2 4.8.2 6.2 1.4 1.4-1.2 3.4-1.6 6.2-1.4V2.9c-2.8-.2-4.8.2-6.2 1.4z" '
         'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M8 4.3v9.5" stroke="currentColor" stroke-width="1.5"/></svg>'
         '<svg width="9" height="9" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

for d, conj in CONJ.items():
    for p in PAGES + SO_PT:
        path = os.path.join(root, d, p)
        if not os.path.exists(path):
            continue
        s = open(path, encoding='utf-8', newline='').read()
        if MARCA in s:
            # já aplicado: só atualiza o CSS e o JS do submenu
            s2 = re.sub(r'<style id="vdse-refm-css">.*?</style>\n', lambda _: CSS, s, flags=re.S)
            s2 = re.sub(r'<script id="vdse-refm-js">.*?</script>\n', lambda _: JS, s2, flags=re.S)
            if s2 != s:
                open(path, 'w', encoding='utf-8', newline='').write(s2)
            print('já tinha', d + p, '(CSS e JS atualizados)' if s2 != s else '')
            continue
        m = re.search(r'const nav = \[.*\];', s)
        linha = m.group(0)
        rot = {}
        for chave in ('glossario', 'fontes'):
            mm = re.search(r',\s*\[([\'"])%s\1,\s*([\'"])(.*?)\2\]' % chave, linha)
            if mm:
                rot[chave] = mm.group(3)
                linha = linha.replace(mm.group(0), '', 1)
            else:  # página montada de uma base que já tinha o submenu (versões traduzidas dos Procedimentos)
                rot[chave] = {'': {'glossario': 'Glossário', 'fontes': 'Fontes'}, 'en/': {'glossario': 'Glossary', 'fontes': 'Sources'},
                              'es/': {'glossario': 'Glosario', 'fontes': 'Fuentes'}}[d][chave]
        s = s.replace(m.group(0), linha, 1)
        rotulo = f"{rot['glossario']} {conj} {rot['fontes'].lower()}"
        # estado ativo (a rolagem marca glossario ou fontes) para o botão e os dois links
        alvo = '    v.rootClass = '
        assert s.count(alvo) == 1, path
        s = s.replace(alvo, "    v.refCls = (s.nav === 'glossario' || s.nav === 'fontes') ? 'refb on' : 'refb';\n"
                            "    v.refG = s.nav === 'glossario' ? 'on' : '';\n"
                            "    v.refF = s.nav === 'fontes' ? 'on' : '';\n" + alvo, 1)
        html = (f'<div class="refm" {MARCA}>'
                f'<button type="button" class="btn {{{{refCls}}}}" aria-haspopup="true" aria-expanded="false" aria-controls="vdse-ref" aria-label="{rotulo}" title="{rotulo}">{LIVRO}</button>'
                f'<nav class="refp" id="vdse-ref" aria-label="{rotulo}"><div>'
                f'<a href="#glossario" class="{{{{refG}}}}">{rot["glossario"]}</a>'
                f'<a href="#fontes" class="{{{{refF}}}}">{rot["fontes"]}</a>'
                f'</div></nav></div>\n')
        mn = re.search(r'<nav class="navrow"[^>]*>.*?</nav>\n', s, re.S)
        s = s[:mn.end()] + html + s[mn.end():]
        assert s.count('</head>') == 1 and s.count('</body>') == 1, path
        s = s.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
        open(path, 'w', encoding='utf-8', newline='').write(s)
        print('ok', d + p, '->', rotulo)
