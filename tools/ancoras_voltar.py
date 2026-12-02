"""Conserta links internos cujo alvo está numa aba fechada (por exemplo, o "↩ voltar" do glossário).

O motor das páginas só desenha a aba aberta, então o termo ou a citação de uma aba fechada não existe
na página quando alguém clica no "↩". Este script lê o código-fonte de cada página, anota em que seção
cada elemento com id está e injeta um script curto: se o alvo de um link "#id" não existir, a página
vai até a seção que contém o termo. Idempotente. Uso: python tools/ancoras_voltar.py site
"""
import sys, os, re, json

root = sys.argv[1]
PAGINAS = ['index.html', 'playbook.html', 'maturidade.html', 'procedimentos.html']
DIRS = ['', 'en/', 'es/']

def mapa(s):
    corpo = s.split('<body', 1)[1]
    secoes = [(m.start(), m.group(1)) for m in re.finditer(r'<section id="([^"]+)"', corpo)]
    ids_sec = {n for _, n in secoes}
    out = {}
    for m in re.finditer(r'\sid="([^"{}]+)"', corpo):
        i = m.group(1)
        if i in ids_sec or i in out:
            continue
        sec = None
        for pos, nome in secoes:
            if pos < m.start():
                sec = nome
            else:
                break
        if sec:
            out[i] = sec
    return out

JS = """<script id="vdse-ancoras-js">
(function(){
var M=%s;
document.addEventListener('click',function(e){
  var a=e.target&&e.target.closest?e.target.closest('a[href^="#"]'):null;if(!a)return;
  var id=decodeURIComponent((a.getAttribute('href')||'').slice(1));if(!id||document.getElementById(id))return;
  var sec=M[id]&&document.getElementById(M[id]);if(!sec)return;
  e.preventDefault();
  var h=document.querySelector('header'),t=h?h.getBoundingClientRect().bottom:0;
  scrollTo({top:Math.max(0,scrollY+sec.getBoundingClientRect().top-t-8),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
  try{history.replaceState(null,'','#'+M[id]);}catch(er){}
},true);
})();
</script>
"""

for d in DIRS:
    for p in PAGINAS:
        path = os.path.join(root, d, p)
        if not os.path.exists(path):
            continue
        s = open(path, encoding='utf-8', newline='').read()
        s = re.sub(r'<script id="vdse-ancoras-js">.*?</script>\n', '', s, flags=re.S)
        m = mapa(s)
        s = s.replace('</body>', JS % json.dumps(m, ensure_ascii=False, separators=(',', ':')) + '</body>', 1)
        open(path, 'w', encoding='utf-8', newline='').write(s)
        print('ok', d + p, len(m), 'ids mapeados')
