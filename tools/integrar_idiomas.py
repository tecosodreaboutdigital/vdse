"""Leva às páginas em inglês e espanhol as mudanças que a versão 1.4 fez nas páginas em português.

Itens (os mesmos de alteracoes.json da 1.4): Procedimentos no menu e na busca, cabeçalho em duas
linhas nas telas largas, quarto botão e rodapé do Framework, parágrafo dos modelos no Playbook,
links dos POPs nas dimensões 07 e 08 e frase em Ambientes na Maturidade, "quatro partes" no
glossário, versão 1.4, página 404 e entradas dos Procedimentos na busca. Também grava os nomes
dos POPs e passos traduzidos em tools/pops/nomes_i18n.json. Idempotente.
Uso (depois de tools/traduzir_procedimentos.py): python tools/integrar_idiomas.py
"""
import os, re, json

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
POPS = ['pop-ambientes', 'pop-codificacao', 'pop-mudancas', 'pop-pipeline', 'pop-release', 'pop-fluxo']
COD = {'pt': 'POP', 'en': 'SOP', 'es': 'POP'}
CSS1 = '@media (min-width:821px){header > div{flex-wrap:nowrap!important}.navrow{min-width:0;flex:0 1 auto}}'
CSS2 = '@media (min-width:821px){header > div{flex-wrap:wrap!important}header > div > a:first-child{margin-right:auto}.navrow{order:2;flex:0 0 100%;width:100%;min-width:0;margin-left:0}html body [id]{scroll-margin-top:124px}}'
BTN = ('<a class="btn" href="procedimentos.html" style="background: #ECE8E1; color: #24282C; text-decoration: none; font-weight: 600; padding: 13px 20px; '
       'border-radius: 6px; min-height: 48px; box-sizing: border-box; display: inline-flex; align-items: center">{t}</a>')
TPL_POP = ('<sc-if value="{{d.hasPop}}" hint-placeholder-val="{{ false }}"><div style="display: flex; flex-wrap: wrap; gap: 6px 12px; font-size: 13px; font-weight: 600">'
           '<sc-for list="{{d.pops}}" as="pp" hint-placeholder-count="1"><a href="{{pp.href}}" style="color: #A9541F">{{pp.label}} ↗</a></sc-for></div></sc-if>')
X = {
 'en': dict(proc='Procedures', mat='Maturity', escala_btn='Maturity scale',
            rod_a='A living document, accompanied by the Team playbook and the Maturity scale.',
            rod_b='A living document, accompanied by the Team playbook, the Maturity scale and the <a href="procedimentos.html" style="color: #A9541F">Procedures</a>.',
            glo_a='The glossary is shared by the three parts of VDSE: framework, playbook and maturity scale.',
            glo_b='The glossary is shared by the four parts of VDSE: framework, playbook, maturity scale and procedures.',
            ver=[('Version 1.3 · Nov 2026', 'Version 1.4 · Dec 2026'), ('Version 1.3, November 2026', 'Version 1.4, December 2026')],
            modelos='The pull request, change request, code review checklist, Definition of Done by level, quality gates matrix, rollback plan and environment inventory templates are in the <a href="procedimentos.html#modelos" style="color: #A9541F; font-weight: 600">Procedures</a>.',
            amb='The procedure that turns these requirements into steps and evidence for audits is <a href="procedimentos.html#pop-ambientes" style="color: #A9541F; font-weight: 600">{p}</a>.'),
 'es': dict(proc='Procedimientos', mat='Madurez', escala_btn='Escala de madurez',
            rod_a='Documento en evolución, acompañado del Playbook para equipos y de la Escala de madurez.',
            rod_b='Documento en evolución, acompañado del Playbook para equipos, de la Escala de madurez y de los <a href="procedimentos.html" style="color: #A9541F">Procedimientos</a>.',
            glo_a='El glosario es común a las tres partes del VDSE: framework, playbook y escala de madurez.',
            glo_b='El glosario es común a las cuatro partes del VDSE: framework, playbook, escala de madurez y procedimientos.',
            ver=[('Versión 1.3 · nov. 2026', 'Versión 1.4 · dic. 2026'), ('Versión 1.3, noviembre de 2026', 'Versión 1.4, diciembre de 2026')],
            modelos='Las plantillas de pull request, solicitud de cambio, checklist de revisión, Definition of Done por nivel, matriz de quality gates, plan de rollback e inventario de ambientes están en los <a href="procedimentos.html#modelos" style="color: #A9541F; font-weight: 600">Procedimientos</a>.',
            amb='El procedimiento que transforma estos requisitos en pasos y evidencias para auditorías es el <a href="procedimentos.html#pop-ambientes" style="color: #A9541F; font-weight: 600">{p}</a>.'),
}

def nomes(lg):
    """Títulos e passos dos POPs lidos da página traduzida."""
    s = open(os.path.join(SITE, lg, 'procedimentos.html'), encoding='utf-8').read()
    out = {}
    for i, pid in enumerate(POPS, 1):
        a = s.find(f'<article id="{pid}"'); b = s.find('</article>', a)
        art = s[a:b]
        titulo = re.sub(r'<[^>]+>', '', re.search(r'<h3[^>]*>(.*?)</h3>', art, re.S).group(1)).strip()
        ol = re.search(r'<ol[^>]*>(.*?)</ol>', art, re.S).group(1)
        passos = [re.sub(r'<[^>]+>', '', x).strip().rstrip('.') for x in re.findall(r'<b>(.*?)</b>', ol, re.S)]
        out[f'POP-0{i}'] = [titulo, passos]
    return out

def idx_proc(lg):
    s = open(os.path.join(SITE, lg, 'procedimentos.html'), encoding='utf-8').read()
    return [x for x in json.loads(s.split('/*IDX*/')[1]) if x[0] == 3 and not str(x[1]).startswith('caso-')]

def busca(s, lg, entradas, nome_pg):
    s = re.sub(r'const PG = \[("[^"]+", "[^"]+", "[^"]+")\], PF = \["index\.html", "playbook\.html", "maturidade\.html"\]',
               lambda m: f'const PG = [{m.group(1)}, "{nome_pg}"], PF = ["index.html", "playbook.html", "maturidade.html", "procedimentos.html"]', s)
    m = re.search(r'/\*IDX\*/(.*?)/\*IDX\*/', s, re.S)
    arr = [x for x in json.loads(m.group(1)) if not (x[0] == 3 and not str(x[1]).startswith('caso-'))]
    return s[:m.start(1)] + json.dumps(arr + entradas, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]

def trocar(s, a, b, obrig=True):
    if b in s:
        return s
    assert (a in s) or not obrig, a[:70]
    return s.replace(a, b, 1)

def integrar(lg):
    x = X[lg]; nm = nomes(lg); ent = idx_proc(lg)
    pop_lbl = {p: f'{COD[lg]}-0{i} {nm[f"POP-0{i}"][0]}' for i, p in enumerate(POPS, 1)}
    for pg in ['index.html', 'playbook.html', 'maturidade.html']:
        p = os.path.join(SITE, lg, pg)
        s = open(p, encoding='utf-8', newline='').read()
        s = trocar(s, CSS1, CSS2)
        s = busca(s, lg, ent, x['proc'])
        if 'procedimentos.html", "' not in s.split('const nav = ', 1)[1][:600] and "procedimentos.html', '" not in s.split('const nav = ', 1)[1][:600]:
            if pg == 'maturidade.html':
                s = s.replace('["playbook.html", "Playbook"], ', f'["playbook.html", "Playbook"], ["procedimentos.html", "{x["proc"]}"], ', 1)
            else:
                s = re.sub(r"(\[(['\"])maturidade\.html\2, (['\"])[^'\"]+\3\])\];", lambda m: m.group(1) + f", [{m.group(2)}procedimentos.html{m.group(2)}, {m.group(2)}{x['proc']}{m.group(2)}]];", s, count=1)
        s = trocar(s, x['glo_a'], x['glo_b'])
        for a, b in x['ver']:
            s = s.replace(a, b)
        if pg == 'index.html':
            alvo = f'align-items: center">{x["escala_btn"]}</a></div>'
            if 'href="procedimentos.html" style="background: #ECE8E1' not in s:
                s = trocar(s, alvo, alvo.replace('</a></div>', '</a>' + BTN.format(t=x['proc']) + '</div>'))
            s = trocar(s, x['rod_a'], x['rod_b'])
        if pg == 'playbook.html' and 'procedimentos.html#modelos' not in s:
            corpo_fim = re.search(r'<script>\s*const VDSE_IDX', s).start()
            i = s.find('AGENTS.md'); assert 0 < i < corpo_fim
            j = s.find('</p>', i) + len('</p>')
            s = s[:j] + f'\n<p style="margin: 0; font-size: 14px; line-height: 1.6; color: #3B4045">{x["modelos"]}</p>' + s[j:]
        if pg == 'maturidade.html':
            popl = ('    const POPL = { ambientes: [["%s", "procedimentos.html#pop-ambientes"]], entrega: [%s] };\n' % (
                pop_lbl['pop-ambientes'], ', '.join(f'["{pop_lbl[p]}", "procedimentos.html#{p}"]' for p in POPS[1:])))
            s = re.sub(r'    const POPL = \{.*?\};\n', '', s)
            alvo = '    v.dimCards = d.D.map((x, i) => ({ '
            assert s.count(alvo) == 1
            s = s.replace(alvo, popl + alvo, 1)
            if 'hasPop: !!POPL' not in s:
                s = s.replace(alvo, alvo + 'hasPop: !!POPL[x[0]], pops: (POPL[x[0]] || []).map((q) => ({ label: q[0], href: q[1] })), ', 1)
            ref_fim = '{{r.label}} <span style="opacity: .7">[{{r.n}}]</span></a></sc-for></div>'
            if '{{d.hasPop}}' not in s:
                s = trocar(s, ref_fim, ref_fim + TPL_POP)
            if 'procedimentos.html#pop-ambientes" style="color: #A9541F; font-weight: 600"' not in s:
                k = s.find('</section>\n\n<section id="autoavaliacao"'); assert k > 0
                s = s[:k] + f'<p style="margin: 18px 0 0; font-size: 15px; line-height: 1.6; color: #3B4045">{x["amb"].format(p=pop_lbl["pop-ambientes"])}</p>\n' + s[k:]
        open(p, 'w', encoding='utf-8', newline='').write(s)
        print('ok', lg + '/' + pg)
    return nm

def pagina_404():
    p = os.path.join(SITE, '404.html'); s = open(p, encoding='utf-8', newline='').read()
    s = s.replace("a:['Framework','Playbook para equipes','Escala de maturidade']", "a:['Framework','Playbook para equipes','Escala de maturidade','Procedimentos']")
    s = s.replace("a:['Framework','Team playbook','Maturity scale']", "a:['Framework','Team playbook','Maturity scale','Procedures']")
    s = s.replace("a:['Framework','Playbook para equipos','Escala de madurez']", "a:['Framework','Playbook para equipos','Escala de madurez','Procedimientos']")
    s = s.replace('Escolha uma das três partes do VDSE.', 'Escolha uma das quatro partes do VDSE.')
    s = s.replace('Choose one of the three parts of VDSE.', 'Choose one of the four parts of VDSE.')
    s = s.replace('Elija una de las tres partes del VDSE.', 'Elija una de las cuatro partes del VDSE.')
    s = s.replace("[['index.html',0],['playbook.html',1],['maturidade.html',2]]", "[['index.html',0],['playbook.html',1],['maturidade.html',2],['procedimentos.html',3]]")
    s = s.replace("if(l==='pt'){var a4=document.createElement('a');a4.href='/procedimentos.html';a4.textContent='Procedimentos';nav.appendChild(a4);}", '')
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok 404.html')

if __name__ == '__main__':
    todos = {}
    for lg in X:
        if os.path.exists(os.path.join(SITE, lg, 'procedimentos.html')):
            todos[lg] = integrar(lg)
    pagina_404()
    os.makedirs(os.path.join(RAIZ, 'tools', 'pops'), exist_ok=True)
    json.dump(todos, open(os.path.join(RAIZ, 'tools', 'pops', 'nomes_i18n.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print('nomes dos POPs:', {lg: [v[0] for v in d.values()] for lg, d in todos.items()})
