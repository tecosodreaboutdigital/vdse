"""Leva a tela até o conteúdo que um botão mudou, quando a mudança aconteceu fora da área visível.

Exemplos: o seletor de nível dos Procedimentos, que muda os POPs mais abaixo; as listas de normas
e de métodos do Playbook, que abrem o detalhe abaixo da dobra; os cartões de nível da Maturidade
no celular. Regra geral, sem depender de cada componente: depois do clique, se nenhuma parte do que
mudou (fora do próprio grupo de botões) estiver na tela, a página rola com suavidade até o início
da mudança, logo abaixo do cabeçalho fixo. Com "reduzir movimento" ligado, o salto é imediato.
Mudanças que já aconteciam antes do clique (animações) são ignoradas.
Idempotente. Uso: python tools/ux_foco.py site
"""
import sys, os, re

root = sys.argv[1]
PAGINAS = ['index.html', 'playbook.html', 'maturidade.html', 'procedimentos.html']
DIRS = ['', 'en/', 'es/']

JS = r"""<script id="vdse-foco-js">
(function(){
var rec=new Map();
var mo=new MutationObserver(function(ms){var t=performance.now();for(var i=0;i<ms.length;i++){var n=ms[i].target;if(n.nodeType!==1)n=n.parentElement;if(n)rec.set(n,t);}});
mo.observe(document.documentElement,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['class','hidden','aria-selected','aria-pressed','aria-expanded','open']});
function grupo(b){var g=b.parentElement;while(g&&g!==document.body&&g.querySelectorAll('button').length<2)g=g.parentElement;if(!g||g===document.body||g.querySelectorAll('button').length>12)g=b.parentElement;return g;}
function topoFixo(){var h=document.querySelector('header');if(!h)return 0;var r=h.getBoundingClientRect();return (getComputedStyle(h).position==='sticky'||getComputedStyle(h).position==='fixed')?Math.max(0,r.bottom):0;}
document.addEventListener('click',function(e){
  var b=e.target&&e.target.closest?e.target.closest('button'):null;
  if(!b||b.closest('header')||b.closest('[role="dialog"]'))return;
  var t0=performance.now(),g=grupo(b);
  var antes=new Set();rec.forEach(function(t,n){if(t>t0-700)antes.add(n);});
  setTimeout(function(){
    var vh=innerHeight,topo=topoFixo(),visivel=false,alvo=null;
    rec.forEach(function(t,n){
      if(t<t0||antes.has(n)||!n.isConnected)return;
      if(n===b||b.contains(n)||n.contains(b)||(g&&g.contains(n))||n.closest('header'))return;
      var cs=getComputedStyle(n);if(cs.position==='fixed')return;
      var r=n.getBoundingClientRect();if(r.width===0&&r.height===0)return;
      if(r.bottom>topo&&r.top<vh){visivel=true;return;}
      if(!alvo||r.top<alvo.top)alvo=r;
    });
    if(visivel||!alvo)return;
    var suave=!matchMedia('(prefers-reduced-motion: reduce)').matches;
    scrollTo({top:Math.max(0,scrollY+alvo.top-topo-16),behavior:suave?'smooth':'auto'});
  },320);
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
        if 'id="vdse-foco-js"' in s:
            s2 = re.sub(r'<script id="vdse-foco-js">.*?</script>\n', lambda _: JS, s, flags=re.S)
            if s2 != s:
                open(path, 'w', encoding='utf-8', newline='').write(s2)
            print('já tinha', d + p, '(atualizado)' if s2 != s else '')
            continue
        assert s.count('</body>') == 1, path
        s = s.replace('</body>', JS + '</body>', 1)
        open(path, 'w', encoding='utf-8', newline='').write(s)
        print('ok', d + p)
