"""Gera llms-full.txt (pt na raiz, en/ e es/) a partir das paginas renderizadas no navegador,
com o conteudo de todas as abas locais expandido."""
import sys, os, re, threading, http.server, functools
from playwright.sync_api import sync_playwright
root = sys.argv[1]
BASE = 'https://vdse.aboutdigital.com.br'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8767), functools.partial(Q, directory=root))
threading.Thread(target=srv.serve_forever, daemon=True).start()
PREP = r"""
 window.__prep=b=>{b.querySelectorAll('script,style,noscript,header,svg,.tip,button,[role=tablist],[aria-hidden="true"]').forEach(e=>e.remove());
   b.querySelectorAll('pre').forEach(p=>{p.textContent='\n```\n'+p.textContent.replace(/\n+$/,'')+'\n```\n';});
   b.querySelectorAll('h1,h2,h3,h4,h5').forEach(h=>{h.prepend('\n'+'#'.repeat(+h.tagName[1]+1)+' ');});
   b.querySelectorAll('li').forEach(li=>li.prepend('- '));};
 window.__ext=el=>{const c=el.cloneNode(true);window.__prep(c);const h=document.createElement('div');h.style.cssText='position:absolute;left:-99999px;width:900px';h.appendChild(c);document.documentElement.appendChild(h);const t=c.innerText;h.remove();return t;};
"""
FINAL = r"""(items)=>{
 const b=document.body.cloneNode(true);
 const keep=[];
 b.querySelectorAll('[data-llm]').forEach(p=>{const j=keep.length;keep.push(items[p.getAttribute('data-llm')]);p.replaceWith('@@ABA'+j+'@@');});
 let t=window.__ext(b);keep.forEach((k,j)=>{t=t.replace('@@ABA'+j+'@@',k);});return t;}"""
def anc(tl, j): return tl.locator('xpath=' + '/'.join(['..']*j))
def processa(page):
    page.evaluate('()=>{' + PREP + '}')
    lists = page.locator('[role=tablist]'); n = lists.count()
    achados = {}; rel = []
    for i in range(n):
        tl = lists.nth(i); tabs = tl.locator('[role=tab]'); m = tabs.count()
        labs = [re.sub(r'\s+',' ',tabs.nth(k).inner_text()).strip() for k in range(m)]
        tabs.nth(0).click(); page.wait_for_timeout(350)
        antes = tl.evaluate('e=>{const r=[];let n=e.parentElement;while(n&&n!==document.body&&r.length<8){r.push(n.innerText);n=n.parentElement;}return r}')
        tabs.nth(1).click(); page.wait_for_timeout(350)
        depois = tl.evaluate('e=>{const r=[];let n=e.parentElement;while(n&&n!==document.body&&r.length<8){r.push(n.innerText);n=n.parentElement;}return r}')
        dif = []
        for j in range(min(len(antes),len(depois))):
            if len(antes[j]) > 40000: break
            a_, d_ = set(antes[j].splitlines()), set(depois[j].splitlines())
            dif.append(a_ ^ d_)
        if not dif or not dif[-1]: rel.append(f'{m} sem mudanca'); tabs.nth(0).click(); page.wait_for_timeout(350); continue
        J = next(j+1 for j in range(len(dif)) if dif[j] == dif[-1])
        if len(antes[J-1]) > 12000: J = next(j+1 for j in range(len(dif)) if dif[j])
        A = anc(tl,J)
        out = ''
        for k in range(m):
            tabs.nth(k).click(); page.wait_for_timeout(350)
            out += f'\n**{labs[k]}**\n\n' + A.evaluate('e=>window.__ext(e)').strip() + '\n'
        tabs.nth(0).click(); page.wait_for_timeout(350)
        achados[i] = (J, out); rel.append(f'{m} ok nivel {J} ({len(out)} car.)')
    for i,(J,out) in achados.items():
        anc(lists.nth(i), J).evaluate(f'e=>e.setAttribute("data-llm","{i}")')
    t = page.evaluate(FINAL, {str(i):o for i,(J,o) in achados.items()})
    return t, rel
HEAD = {
 '': ('VDSE · Value-Driven Software Engineering: texto integral em português',
      'Versão em texto das quatro partes do VDSE, gerada a partir das páginas publicadas, para leitura por modelos de linguagem. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Versão 1.4, dezembro de 2026. Licenças: toda a parte Procedimentos (página, POPs e modelos) é licenciada sob CC BY-NC 4.0, para uso não comercial com crédito ao autor (https://creativecommons.org/licenses/by-nc/4.0/); o Framework, o Playbook e a Escala de maturidade têm todos os direitos reservados. Fonte oficial: '+BASE+'/'),
 'en/': ('VDSE · Value-Driven Software Engineering: full text in English',
      'Text version of the four parts of VDSE, generated from the published pages for reading by language models. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Version 1.4, December 2026. Licenses: the Procedures (page, SOPs and templates) are licensed under CC BY-NC 4.0, for non-commercial use with credit to the author (https://creativecommons.org/licenses/by-nc/4.0/); the Framework, Playbook and Maturity scale have all rights reserved. Official source: '+BASE+'/en/'),
 'es/': ('VDSE · Value-Driven Software Engineering: texto completo en español',
      'Versión en texto de las cuatro partes del VDSE, generada a partir de las páginas publicadas para lectura por modelos de lenguaje. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Versión 1.4, diciembre de 2026. Licencias: los Procedimientos (página, POP y plantillas) tienen licencia CC BY-NC 4.0, para uso no comercial con crédito al autor (https://creativecommons.org/licenses/by-nc/4.0/); el Framework, el Playbook y la Escala de madurez tienen todos los derechos reservados. Fuente oficial: '+BASE+'/es/'),
}
with sync_playwright() as p:
    b = p.chromium.launch()
    for d,(h1,intro) in HEAD.items():
        parts = [f'# {h1}\n\n> {intro}\n']
        for pg in ['index.html','playbook.html','maturidade.html','procedimentos.html']:
            page = b.new_page(viewport={'width':1366,'height':900}, reduced_motion='reduce')
            page.goto(f'http://127.0.0.1:8767/{d}{pg}', wait_until='networkidle'); page.wait_for_timeout(800)
            title = page.title()
            t, rel = processa(page); print(d+pg, rel)
            t = t.replace('[+]','')
            # parágrafos longos repetidos (o mesmo texto em cada aba) ficam só na primeira vez
            vistos, linhas = set(), []
            for ln in t.split('\n'):
                k = ln.strip()
                if len(k) >= 120 and not k.startswith(('|', '-', '```')) and k in vistos: continue
                vistos.add(k); linhas.append(ln)
            t = '\n'.join(linhas)
            t = re.sub(r'[ \t]+\n', '\n', t); t = re.sub(r'\n{3,}', '\n\n', t).strip()
            u = BASE + '/' + d + ('' if pg=='index.html' else pg)
            parts.append(f'\n---\n\n# {title}\n\nURL: {u}\n\n{t}\n')
            page.close()
        out = os.path.join(root, d, 'llms-full.txt')
        open(out,'w',encoding='utf-8',newline='\n').write('\n'.join(parts))
        print(out, os.path.getsize(out))
    b.close()
srv.shutdown()
