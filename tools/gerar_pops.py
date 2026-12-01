"""Gera os POPs do VDSE para download, em Markdown e PDF, a partir da página publicada.

Lê os seis POPs de site/procedimentos.html (renderizada no navegador, com tools/pops/extrair.js),
monta cada documento no formato de documento controlado (controle do documento, corpo, histórico
de revisões e aprovação) e grava:
  site/procedimentos/downloads/VDSE-POP-0N-<Nome>-v1.4.md e .pdf
  site/procedimentos/downloads/VDSE-Procedimentos-v1.4-pt-BR.zip (seis POPs + oito modelos + licença)
  procedimentos/pops/VDSE-POP-0N-<Nome>-v1.4.md (cópia para leitura no GitHub)
Exige Python e Playwright. Uso: python tools/gerar_pops.py
"""
import os, re, json, base64, zipfile, threading, http.server, functools, html, datetime
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
SAIDA = os.path.join(SITE, 'procedimentos', 'downloads')
ESPELHO = os.path.join(RAIZ, 'procedimentos', 'pops')
BASE = 'https://vdse.aboutdigital.com.br'
VERSAO = '1.4'
DATA = '2026-12-01'
LIC_NOME = 'Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0)'
LIC_URL = 'https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br'
AUTOR = 'Fernando “Teco” Sodré · About Digital Inovação em Negócios'
ARQ = {'pop-ambientes': 'Ambientes', 'pop-codificacao': 'Codificacao-e-revisao', 'pop-mudancas': 'Gestao-de-mudancas',
       'pop-pipeline': 'Pipeline-de-CI-CD', 'pop-release': 'Release-e-reversao', 'pop-fluxo': 'Fluxo-upstream-e-downstream'}
MODELOS = {  # nome no POP -> arquivo do modelo no repositório
    'Modelo de pull request': '.github/pull_request_template.md',
    'Solicitação de mudança (CR)': 'procedimentos/templates/change_request.md',
    'Checklist de revisão de código': 'procedimentos/templates/checklist_revisao.md',
    'Definition of Done por nível': 'procedimentos/templates/definition_of_done_por_nivel.md',
    'Matriz de quality gates': 'procedimentos/templates/matriz_quality_gates.md',
    'Plano de rollback': 'procedimentos/templates/plano_rollback.md',
    'Inventário de ambientes': 'procedimentos/templates/inventario_ambientes.md',
    'Modelo de POP': 'procedimentos/templates/modelo_pop.md',
}

def nome_arquivo(pid, n, ext):
    return f'VDSE-POP-{n:02d}-{ARQ[pid]}-v{VERSAO}.{ext}'

def extrair():
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8782), functools.partial(Q, directory=SITE))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    js = open(os.path.join(RAIZ, 'tools', 'pops', 'extrair.js'), encoding='utf-8').read()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1366, 'height': 900})
        pg.goto('http://127.0.0.1:8782/procedimentos.html', wait_until='networkidle'); pg.wait_for_timeout(800)
        d = pg.evaluate(js); b.close()
    srv.shutdown()
    return d

def renumerar(P, refs, extra=''):
    """Renumera as citações [n] da página na ordem em que aparecem no documento."""
    campos = [P['objetivo'], P['escopo'], P['papeis'].get('ENTRADAS', '')] + [x['texto'] for x in P['passos']] + \
             [P['criterios']] + [i['texto'] for n in P['niveis'] for i in n['itens']] + \
             [r['texto'] for r in P['registros']] + P['indicadores'] + [P['normas'], extra]
    ordem = []
    for c in campos:
        for n in re.findall(r'\[(\d+)\]', c):
            if n not in ordem: ordem.append(n)
    mapa = {n: str(i + 1) for i, n in enumerate(ordem)}
    sub = lambda s: re.sub(r'\[(\d+)\]', lambda m: '[' + mapa.get(m.group(1), m.group(1)) + ']', s)
    lista = [(mapa[n], refs.get(n, {'texto': '', 'url': ''})) for n in ordem]
    return sub, lista

def partes(s, sep=';'):
    return [x.strip().rstrip('.') for x in s.split(sep) if x.strip()]

def indicador_meta(t):
    m = re.search(r'\(meta ([^)]*)\)', t)
    return (t[:m.start()].strip(), m.group(1)) if m else (t, '[definir]')

def casos_do_pop(pop):
    """Casos da seção Faça e Evite ligados a este POP (site/procedimentos/casos.json, gerado por tools/faca_evite.py)."""
    p = os.path.join(SITE, 'procedimentos', 'casos.json')
    if not os.path.exists(p):
        return []
    rot = {'evite': 'Evite', 'faca': 'Faça', 'evite-faca': 'Evite → Faça'}
    out = []
    for c in json.load(open(p, encoding='utf-8'))['casos']:
        for q in c['pops']:
            if q['pop'] == pop and c['local'] == 'procedimentos':
                f = c['fontes'][0]
                out.append({'id': c['id'], 'rot': rot[c['rotulo']], 'titulo': c['titulo']['pt'], 'passos': q['passos'],
                            'licao': c['licao']['pt'], 'fonte': f['rotulo'], 'url': f['url']})
    return out

def documento(P, n, refs, aviso):
    sub, lista = renumerar(P, refs, aviso)
    codigo = f'VDSE-POP-{n:02d}'
    dim = ' · '.join(x.strip().capitalize() for x in re.sub(r'^POP-\d+\s*·\s*', '', P['sobre']).split('·'))
    url = f'{BASE}/procedimentos.html#{P["id"]}'
    D = {'codigo': codigo, 'titulo': P['titulo'], 'dim': dim, 'url': url, 'n': n}
    D['secoes'] = []
    S = D['secoes'].append
    S(('Objetivo', [('p', sub(P['objetivo']))]))
    S(('Escopo', [('p', sub(P['escopo']))]))
    termos = sorted(P['termos'], key=lambda t: t['termo'].lower())
    S(('Termos e definições', [('dl', [(t['termo'][:1].upper() + t['termo'][1:], t['def']) for t in termos])]))
    S(('Papéis e responsabilidades', [('table', ['Papel', 'Quem', 'Nome na organização'],
       [['Executa', P['papeis'].get('EXECUTA', '').rstrip('.'), '[nome e cargo]'],
        ['Aprova', P['papeis'].get('APROVA', '').rstrip('.'), '[nome e cargo]'],
        ['Audita', P['papeis'].get('AUDITA', '').rstrip('.'), '[nome e cargo]']])]))
    S(('Entradas', [('ul', [sub(x) for x in partes(P['papeis'].get('ENTRADAS', ''))])]))
    passos = []
    for i, ps in enumerate(P['passos']):
        m = P['matriz'][i] if i < len(P['matriz']) else ['', '', '', '']
        passos.append((ps['rotulo'], sub(ps['texto']), m[1], m[3]))
    S(('Procedimento', [('passos', passos)]))
    S(('Critérios de saída', [('ul', [sub(x) for x in partes(P['criterios'])])]))
    niv = []
    for nv in P['niveis']:
        niv.append((nv['nivel'], [(sub(i['texto']), i['recomendado']) for i in nv['itens']]))
    S(('Exigências por nível de maturidade', [('p', 'Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.'),
       ('niveis', niv),
       ('p', 'Itens marcados como recomendado detalham, em nível operacional, o que a escala de maturidade do VDSE pede, mas ainda não constam dela: são recomendações, propostas para a próxima revisão da escala. Os demais itens repetem a escala e são exigidos no nível indicado.')]))
    S(('Registros e evidências', [('table', ['Registro', 'Conteúdo', 'Onde fica', 'Retenção', 'Responsável'],
       [[r['nome'], sub(r['texto']).rstrip('.'), '[sistema ou pasta]', '[prazo]', '[papel]'] for r in P['registros']])]))
    S(('Indicadores', [('table', ['Indicador', 'Meta', 'Frequência', 'Responsável'],
       [[sub(a), b, '[mensal]', '[papel]'] for a, b in map(indicador_meta, P['indicadores'])])]))
    S(('Matriz de rastreabilidade', [('table', ['Passo', 'Registro gerado', 'Norma e cláusula ou controle', 'A partir do nível'], P['matriz']),
       ('p', 'Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.')]))
    mods = []
    for m in [x.strip() for x in P['modelos'].split('·') if x.strip()]:
        arq = MODELOS.get(m)
        mods.append((m, f'{BASE}/procedimentos.html#modelos' if arq else '', arq or ''))
    S(('Modelos relacionados', [('modelos', mods)]))
    casos = casos_do_pop(P['sobre'][:6])
    if casos:
        S(('Casos reais relacionados', [('p', f'Casos públicos com fonte conferida, da seção Faça e Evite ({BASE}/procedimentos.html#faca-evite). '
                                              'Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.'),
                                         ('casos', casos)]))
    S(('Aviso sobre certificação', [('p', sub(aviso))]))
    S(('Normas e referências', [('p', sub(P['normas'])), ('refs', lista)]))
    S(('Histórico de revisões', [('table', ['Versão', 'Data', 'Descrição da mudança', 'Responsável'],
       [[f'VDSE {VERSAO}', DATA, 'Modelo publicado pelo VDSE.', AUTOR],
        ['[1.0]', '[AAAA-MM-DD]', '[Adaptação para a organização]', '[nome]']])]))
    S(('Aprovação', [('table', ['Papel', 'Nome', 'Assinatura', 'Data'],
       [['Elaborado por', '', '', ''], ['Revisado por', '', '', ''], ['Aprovado por', '', '', '']])]))
    return D

CONTROLE = lambda D: [['Código', f'{D["codigo"]} (substitua pelo código da sua organização)'], ['Título', D['titulo']],
                      ['Processo na escala VDSE', D['dim']], ['Versão do modelo VDSE', VERSAO], ['Versão na organização', '[x.y]'],
                      ['Dono do processo', '[nome e cargo]'], ['Nível de maturidade declarado', '[2 | 3 | 4 | 5]'],
                      ['Vigência a partir de', '[AAAA-MM-DD]'], ['Próxima revisão', '[AAAA-MM-DD]'], ['Classificação', '[uso interno]']]

def md_tabela(cab, linhas):
    esc = lambda c: str(c).replace('|', '\\|')
    return '\n'.join(['| ' + ' | '.join(cab) + ' |', '|' + '---|' * len(cab)] + ['| ' + ' | '.join(esc(c) for c in l) + ' |' for l in linhas])

def para_md(D):
    L = ['---', f'documento: {D["codigo"]}', f'titulo: "{D["titulo"]}"', 'tipo: Procedimento Operacional Padrão (POP)',
         f'versao_do_modelo: "{VERSAO}"', f'data: {DATA}', 'idioma: pt-BR', f'origem: {D["url"]}',
         'licenca: CC BY-NC 4.0', f'licenca_url: {LIC_URL}', f'autor: "{AUTOR}"', '---', '',
         '<!--', f'VDSE · {D["codigo"]} · {D["titulo"]}', 'Instruções para agentes de código:',
         '- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.',
         '- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.',
         '- Não cite cláusula ou controle de norma sem conferir na fonte oficial.',
         '- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.', '-->', '',
         f'# {D["codigo"]} · {D["titulo"]}', '', f'Procedimento Operacional Padrão do VDSE · {D["dim"]}', '',
         f'> Licença [CC BY-NC 4.0]({LIC_URL}): pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor.', '',
         '## Controle do documento', '', md_tabela(['Campo', 'Valor'], CONTROLE(D)), '']
    for i, (tit, blocos) in enumerate(D['secoes'], 1):
        L += [f'## {i}. {tit}', '']
        for tipo, *dados in blocos:
            if tipo == 'p': L += [dados[0], '']
            elif tipo == 'ul': L += [f'- {x}' for x in dados[0]] + ['']
            elif tipo == 'dl': L += [f'- **{a}.** {b}' for a, b in dados[0]] + ['']
            elif tipo == 'table': L += [md_tabela(dados[0], dados[1]), '']
            elif tipo == 'passos':
                for k, (rot, txt, reg, niv) in enumerate(dados[0], 1):
                    L.append(f'{k}. **{rot}.** {txt}  ')
                    L.append(f'   Registro gerado: {reg}. Exigido a partir do {niv.lower()}.' if reg else '')
                L.append('')
            elif tipo == 'niveis':
                for nome, itens in dados[0]:
                    L += [f'### {nome}', ''] + [f'- [ ] {t}' + (' *(recomendado)*' if r else '') for t, r in itens] + ['']
            elif tipo == 'modelos':
                L += [f'- {m}' + (f' · arquivo `{a}`, em {BASE}/procedimentos.html#modelos' if a else '') for m, u, a in dados[0]] + ['']
            elif tipo == 'casos':
                for c in dados[0]:
                    L.append(f'- **{c["rot"]} · {c["titulo"]}** ({c["id"]}, passo{"s" if len(c["passos"]) > 1 else ""} {", ".join(map(str, c["passos"]))}). '
                             + (f'Lição: {c["licao"]} ' if c['licao'] else '') + f'Fonte: {c["fonte"]} {c["url"]}')
                L.append('')
            elif tipo == 'refs':
                L += [f'{n}. {r["texto"]} {r["url"]}'.strip() for n, r in dados[0]] + ['']
    L += ['---', '', f'{D["codigo"]} · {D["titulo"]} · modelo VDSE {VERSAO}, dezembro de 2026. © 2026 {AUTOR}.',
          f'Licenciado sob {LIC_NOME}: {LIC_URL}. Pode ser copiado, adaptado e compartilhado para fins não comerciais, '
          'com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.',
          f'Origem: {D["url"]}', '']
    return '\n'.join(L)

CSS = """
@page{size:A4;margin:22mm 18mm 20mm}
*{box-sizing:border-box}body{font:400 10pt/1.5 'Inter',Arial,sans-serif;color:#24282C;margin:0}
h1,h2,h3{font-family:'Source Serif 4',Georgia,serif;font-weight:500;color:#24282C;margin:0}
.capa{display:flex;justify-content:space-between;align-items:flex-start;gap:20px;margin-bottom:14px}
.capa img{height:34px}.sobre{font:600 8pt/1.3 'Inter',Arial,sans-serif;letter-spacing:.1em;color:#A9541F;text-transform:uppercase}
h1{font-size:24pt;line-height:1.1;margin:6px 0 4px}.sub{color:#686C6F;font-size:9.5pt}
h2{font-size:13.5pt;margin:18px 0 6px;break-after:avoid}h3{font-size:10.5pt;font-family:'Inter',Arial,sans-serif;font-weight:600;margin:8px 0 3px;break-after:avoid}
p{margin:0 0 6px}ul,ol{margin:0 0 6px;padding-left:18px}li{margin:0 0 3px}
table{width:100%;border-collapse:collapse;margin:4px 0 8px;font-size:8.8pt;break-inside:auto}
th{text-align:left;font-weight:600;color:#686C6F;font-size:7.8pt;letter-spacing:.06em;text-transform:uppercase;border-bottom:1px solid #B9B4AC;padding:5px 6px}
td{border-bottom:1px solid #ECE8E1;padding:5px 6px;vertical-align:top}tr{break-inside:avoid}
.ctrl td:first-child{width:34%;color:#686C6F}
.passo{margin:0 0 7px;break-inside:avoid}.passo b{color:#24282C}.reg{color:#686C6F;font-size:8.6pt}
.niv{display:grid;grid-template-columns:1fr 1fr;gap:6px 18px}.niv div{break-inside:avoid}
.rec{color:#A9541F;font-size:8pt;font-weight:600;white-space:nowrap}
.box{background:#F6F4F0;border-radius:6px;padding:8px 10px;margin:4px 0 8px}
.lic{margin-top:18px;padding-top:8px;border-top:1px solid #DDD8CF;color:#686C6F;font-size:8.2pt}
.lic a{color:#686C6F}a{color:#1A6FA0;text-decoration:none}
dl{margin:0}dt{font-weight:600;display:inline}dd{display:inline;margin:0}dd:after{content:'';display:block;margin-bottom:3px}
"""

def para_html(D, logo):
    e = html.escape
    def tabela(cab, linhas, cls=''):
        return f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{e(c)}</th>' for c in cab) + '</tr></thead><tbody>' + \
               ''.join('<tr>' + ''.join(f'<td>{e(str(c))}</td>' for c in l) + '</tr>' for l in linhas) + '</tbody></table>'
    H = [f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{e(D["codigo"])} · {e(D["titulo"])}</title>',
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Source+Serif+4:opsz,wght@8..60,500&display=swap" rel="stylesheet">',
         f'<style>{CSS}</style></head><body>',
         f'<div class="capa"><div><div class="sobre">Procedimento Operacional Padrão · VDSE {VERSAO}</div>'
         f'<h1>{e(D["codigo"])} · {e(D["titulo"])}</h1><div class="sub">{e(D["dim"])}</div><div class="sub">Licença <a href="{LIC_URL}">CC BY-NC 4.0</a>: uso não comercial, com crédito ao autor.</div></div>'
         f'<img src="data:image/png;base64,{logo}" alt="About Digital"></div>',
         '<h2>Controle do documento</h2>', tabela(['Campo', 'Valor'], CONTROLE(D), 'ctrl')]
    for i, (tit, blocos) in enumerate(D['secoes'], 1):
        H.append(f'<h2>{i}. {e(tit)}</h2>')
        for tipo, *dados in blocos:
            if tipo == 'p': H.append(f'<p>{e(dados[0])}</p>' if tit != 'Aviso sobre certificação' else f'<p class="box">{e(dados[0])}</p>')
            elif tipo == 'ul': H.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in dados[0]) + '</ul>')
            elif tipo == 'dl': H.append('<dl>' + ''.join(f'<dt>{e(a)}.</dt> <dd>{e(b)}</dd>' for a, b in dados[0]) + '</dl>')
            elif tipo == 'table': H.append(tabela(dados[0], dados[1]))
            elif tipo == 'passos':
                for k, (rot, txt, reg, niv) in enumerate(dados[0], 1):
                    H.append(f'<div class="passo"><b>{k}. {e(rot)}.</b> {e(txt)}' + (f'<br><span class="reg">Registro gerado: {e(reg)} · exigido a partir do {e(niv.lower())}</span>' if reg else '') + '</div>')
            elif tipo == 'niveis':
                H.append('<div class="niv">' + ''.join(f'<div><h3>{e(nome)}</h3><ul>' + ''.join(f'<li>☐ {e(t)}' + (' <span class="rec">recomendado</span>' if r else '') + '</li>' for t, r in itens) + '</ul></div>' for nome, itens in dados[0]) + '</div>')
            elif tipo == 'modelos':
                H.append('<ul>' + ''.join(f'<li>{e(m)}' + (f' · <code>{e(a)}</code>' if a else '') + '</li>' for m, u, a in dados[0]) + '</ul>')
            elif tipo == 'casos':
                H.append('<ul>' + ''.join(f'<li><b>{e(c["rot"])} · {e(c["titulo"])}</b> ({e(c["id"])}, passo{"s" if len(c["passos"]) > 1 else ""} {", ".join(map(str, c["passos"]))}). '
                                          + (f'Lição: {e(c["licao"])} ' if c['licao'] else '') + f'Fonte: <a href="{e(c["url"])}">{e(c["fonte"])}</a></li>' for c in dados[0]) + '</ul>')
            elif tipo == 'refs':
                H.append('<ol>' + ''.join(f'<li value="{n}">{e(r["texto"])} <a href="{e(r["url"])}">{e(r["url"])}</a></li>' for n, r in dados[0]) + '</ol>')
    H.append(f'<div class="lic">{e(D["codigo"])} · {e(D["titulo"])} · modelo VDSE {VERSAO}, dezembro de 2026. © 2026 {e(AUTOR)}.<br>'
             f'Licenciado sob {e(LIC_NOME)}: <a href="{LIC_URL}">{LIC_URL}</a>. Pode ser copiado, adaptado e compartilhado para fins não comerciais, '
             f'com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.<br>Origem: <a href="{e(D["url"])}">{e(D["url"])}</a></div>')
    H.append('</body></html>')
    return ''.join(H)

RODAPE = ("<div style=\"font:7.5pt Arial,sans-serif;color:#686C6F;width:100%;padding:0 18mm;display:flex;justify-content:space-between\">"
          "<span>{cod} · {tit} · VDSE {v} · CC BY-NC 4.0</span><span>página <span class=\"pageNumber\"></span> de <span class=\"totalPages\"></span></span></div>")

def main():
    d = extrair()
    assert len(d['pops']) == 6 and d['aviso'], 'extração incompleta'
    os.makedirs(SAIDA, exist_ok=True); os.makedirs(ESPELHO, exist_ok=True)
    logo = base64.b64encode(open(os.path.join(RAIZ, 'tools', 'pops', 'logo-about-digital.png'), 'rb').read()).decode()
    docs = [documento(P, n, d['refs'], d['aviso']) for n, P in enumerate(d['pops'], 1)]
    gerados = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for P, D in zip(d['pops'], docs):
            md = para_md(D)
            for pasta in (SAIDA, ESPELHO):
                open(os.path.join(pasta, nome_arquivo(P['id'], D['n'], 'md')), 'w', encoding='utf-8', newline='\n').write(md)
            pg.set_content(para_html(D, logo), wait_until='networkidle'); pg.evaluate('document.fonts.ready')
            pdf = os.path.join(SAIDA, nome_arquivo(P['id'], D['n'], 'pdf'))
            pg.pdf(path=pdf, format='A4', print_background=True, display_header_footer=True, header_template='<span></span>',
                   footer_template=RODAPE.format(cod=D['codigo'], tit=html.escape(D['titulo']), v=VERSAO),
                   margin={'top': '18mm', 'bottom': '18mm', 'left': '18mm', 'right': '18mm'})
            gerados.append((P['id'], D))
            print('ok', nome_arquivo(P['id'], D['n'], 'md|pdf'), os.path.getsize(pdf) // 1024, 'KB')
        b.close()
    # pacote completo
    z = os.path.join(SAIDA, f'VDSE-Procedimentos-v{VERSAO}-pt-BR.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as Z:
        raiz = f'VDSE-Procedimentos-v{VERSAO}-pt-BR/'
        for pid, D in gerados:
            for ext in ('md', 'pdf'):
                Z.write(os.path.join(SAIDA, nome_arquivo(pid, D['n'], ext)), raiz + 'POPs/' + nome_arquivo(pid, D['n'], ext))
        for nome, rel in MODELOS.items():
            Z.write(os.path.join(RAIZ, rel), raiz + 'modelos/' + rel)
        Z.writestr(raiz + 'LICENCA.txt',
                   f'VDSE · Procedimentos, versão {VERSAO} (dezembro de 2026)\n© 2026 {AUTOR}\n\n'
                   f'Todo o conteúdo deste pacote (os seis POPs, em Markdown e PDF, e os oito modelos) é licenciado sob\n{LIC_NOME}\n{LIC_URL}\n\n'
                   'Você pode copiar, adaptar e compartilhar para fins não comerciais, com crédito ao autor, link para a licença\n'
                   'e indicação das alterações. Para uso comercial, fale com o autor: tecosodre@aboutdigital.com.br\n\n'
                   f'Origem: {BASE}/procedimentos.html\n')
    print('ok', os.path.basename(z), os.path.getsize(z) // 1024, 'KB')

if __name__ == '__main__':
    main()
