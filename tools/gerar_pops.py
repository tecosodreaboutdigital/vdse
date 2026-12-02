"""Gera os POPs do VDSE para download, em Markdown e PDF, nos três idiomas, a partir das páginas publicadas.

Lê os seis POPs de site/<idioma>/procedimentos.html (renderizada no navegador, com tools/pops/extrair.js),
monta cada documento no formato de documento controlado (controle do documento, corpo, histórico de
revisões e aprovação) e grava, para cada idioma:
  site/procedimentos/downloads/[en/|es/]<arquivo>.md e .pdf, o pacote .zip e manifesto.json
  procedimentos/pops/[en/|es/]<arquivo>.md (cópia para leitura no GitHub)
Os modelos em inglês e espanhol saem da página traduzida para procedimentos/templates/en e /es.
Exige Python e Playwright. Uso: python tools/gerar_pops.py
"""
import os, re, json, base64, zipfile, threading, http.server, functools, html, unicodedata
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
BASE = 'https://vdse.aboutdigital.com.br'
VERSAO = '1.4'
DATA = '2026-12-01'
AUTOR = 'Fernando “Teco” Sodré · About Digital Inovação em Negócios'
POPS = ['pop-ambientes', 'pop-codificacao', 'pop-mudancas', 'pop-pipeline', 'pop-release', 'pop-fluxo']
ARQ_PT = {'pop-ambientes': 'Ambientes', 'pop-codificacao': 'Codificacao-e-revisao', 'pop-mudancas': 'Gestao-de-mudancas',
          'pop-pipeline': 'Pipeline-de-CI-CD', 'pop-release': 'Release-e-reversao', 'pop-fluxo': 'Fluxo-upstream-e-downstream'}
MODELOS_PT = {  # nome do modelo na página em português -> arquivo do modelo no repositório
    'Modelo de pull request': '.github/pull_request_template.md',
    'Solicitação de mudança (CR)': 'procedimentos/templates/change_request.md',
    'Checklist de revisão de código': 'procedimentos/templates/checklist_revisao.md',
    'Definition of Done por nível': 'procedimentos/templates/definition_of_done_por_nivel.md',
    'Matriz de quality gates': 'procedimentos/templates/matriz_quality_gates.md',
    'Plano de rollback': 'procedimentos/templates/plano_rollback.md',
    'Inventário de ambientes': 'procedimentos/templates/inventario_ambientes.md',
    'Modelo de POP': 'procedimentos/templates/modelo_pop.md',
}
ROTULOS_PT = dict(objetivo='Objetivo.', escopo='Escopo.', criterios='Critérios de saída.', normas='Normas de referência.', modelos='Modelos.',
                  papeis=['EXECUTA', 'APROVA', 'AUDITA', 'ENTRADAS'], registros='REGISTROS E EVIDÊNCIAS', indicadores='INDICADORES',
                  estados=['EXIGIDO', 'PRÓXIMO NÍVEL', 'PLANO'])

TX = {
 'pt': dict(dir='', h='pt-BR', cod='POP', zip=f'VDSE-Procedimentos-v{VERSAO}-pt-BR.zip', suf='', pagina='procedimentos.html',
            lic_nome='Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0)', lic_url='https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br',
            tipo='Procedimento Operacional Padrão (POP)', sobre='Procedimento Operacional Padrão', sobre_vdse='Procedimento Operacional Padrão do VDSE',
            lic_curta='pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor', licenca='Licença',
            lic_pdf='uso não comercial, com crédito ao autor',
            agentes=['Instruções para agentes de código:', '- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.',
                     '- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.',
                     '- Não cite cláusula ou controle de norma sem conferir na fonte oficial.',
                     '- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.'],
            controle='Controle do documento', campo='Campo', valor='Valor',
            ctrl=['Código', '{c} (substitua pelo código da sua organização)', 'Título', 'Processo na escala VDSE', 'Versão do modelo VDSE', 'Versão na organização',
                  'Dono do processo', '[nome e cargo]', 'Nível de maturidade declarado', 'Vigência a partir de', '[AAAA-MM-DD]', 'Próxima revisão', 'Classificação', '[uso interno]'],
            s=['Objetivo', 'Escopo', 'Termos e definições', 'Papéis e responsabilidades', 'Entradas', 'Procedimento', 'Critérios de saída',
               'Exigências por nível de maturidade', 'Registros e evidências', 'Indicadores', 'Matriz de rastreabilidade', 'Modelos relacionados',
               'Casos reais relacionados', 'Aviso sobre certificação', 'Normas e referências', 'Histórico de revisões', 'Aprovação'],
            papeis=['Papel', 'Quem', 'Nome na organização', 'Executa', 'Aprova', 'Audita'],
            niv_intro='Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.',
            reg=['Registro', 'Conteúdo', 'Onde fica', 'Retenção', 'Responsável', '[sistema ou pasta]', '[prazo]', '[papel]'],
            ind=['Indicador', 'Meta', 'Frequência', 'Responsável', '[definir]', '[mensal]', '[papel]'], meta=r'\(meta ([^)]*)\)',
            mat=['Passo', 'Registro gerado', 'Norma e cláusula ou controle', 'A partir do nível'],
            mat_nota='Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.',
            arquivo='arquivo', em='em', casos_intro='Casos públicos com fonte conferida, da seção Faça e Evite ({u}). Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.',
            passo='passo', passos='passos', licao='Lição', fonte='Fonte', rot={'evite': 'Evite', 'faca': 'Faça', 'evite-faca': 'Evite → Faça'},
            hist=['Versão', 'Data', 'Descrição da mudança', 'Responsável', 'Modelo publicado pelo VDSE.', '[AAAA-MM-DD]', '[Adaptação para a organização]', '[nome]'],
            aprov=['Papel', 'Nome', 'Assinatura', 'Data', 'Elaborado por', 'Revisado por', 'Aprovado por'],
            reg_gerado='Registro gerado', exigido='Exigido a partir do', recomendado='recomendado',
            rodape_md='{c} · {t} · modelo VDSE {v}, dezembro de 2026. © 2026 {a}.',
            lic_longa='Licenciado sob {n}: {u}. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.',
            origem='Origem', pagina_de='página <span class="pageNumber"></span> de <span class="totalPages"></span>',
            pacote_pops='POPs', pacote_mod='modelos', lic_arq='LICENCA.txt',
            lic_txt='VDSE · Procedimentos, versão {v} (dezembro de 2026)\n© 2026 {a}\n\nTodo o conteúdo deste pacote (os seis POPs, em Markdown e PDF, e os oito modelos) é licenciado sob\n{n}\n{u}\n\nVocê pode copiar, adaptar e compartilhar para fins não comerciais, com crédito ao autor, link para a licença\ne indicação das alterações. Para uso comercial, fale com o autor: tecosodre@aboutdigital.com.br\n\nOrigem: {o}\n'),
 'en': dict(dir='en/', h='en', cod='SOP', zip=f'VDSE-Procedures-v{VERSAO}-en.zip', suf='-en', pagina='en/procedimentos.html',
            lic_nome='Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)', lic_url='https://creativecommons.org/licenses/by-nc/4.0/deed.en',
            tipo='Standard Operating Procedure (SOP)', sobre='Standard Operating Procedure', sobre_vdse='VDSE Standard Operating Procedure',
            lic_curta='may be copied, adapted and shared for non-commercial purposes, with credit to the author', licenca='License',
            lic_pdf='non-commercial use, with credit to the author',
            agentes=['Instructions for coding agents:', "- Fill in the fields in brackets with the organization's data; do not invent names, deadlines or targets.",
                     '- Keep the traceability matrix consistent with the steps: each step produces a record.',
                     '- Do not cite a clause or control of a standard without checking the official source.',
                     '- Keep the credit and the CC BY-NC 4.0 license in the footer and state the changes made.'],
            controle='Document control', campo='Field', valor='Value',
            ctrl=['Code', "{c} (replace with your organization's code)", 'Title', 'Process in the VDSE scale', 'VDSE template version', 'Version in the organization',
                  'Process owner', '[name and role]', 'Declared maturity level', 'Effective from', '[YYYY-MM-DD]', 'Next review', 'Classification', '[internal use]'],
            s=['Objective', 'Scope', 'Terms and definitions', 'Roles and responsibilities', 'Inputs', 'Procedure', 'Exit criteria',
               'Requirements by maturity level', 'Records and evidence', 'Indicators', 'Traceability matrix', 'Related templates',
               'Related real cases', 'Note on certification', 'Standards and references', 'Revision history', 'Approval'],
            papeis=['Role', 'Who', 'Name in the organization', 'Performed by', 'Approved by', 'Audited by'],
            niv_intro="Meet the requirements up to the team's declared level in this process. Those of the levels above form the improvement plan. Level 1 is the starting point and has no procedure.",
            reg=['Record', 'Content', 'Where it is kept', 'Retention', 'Owner', '[system or folder]', '[period]', '[role]'],
            ind=['Indicator', 'Target', 'Frequency', 'Owner', '[define]', '[monthly]', '[role]'], meta=r'\((?:target|goal) ([^)]*)\)',
            mat=['Step', 'Record produced', 'Standard and clause or control', 'From level'],
            mat_nota='Clause titles are informal translations. The text of the standards is paid and should be checked in the official edition.',
            arquivo='file', em='at', casos_intro="Public cases with checked sources, from the Dos & Don'ts section ({u}). Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.",
            passo='step', passos='steps', licao='Lesson', fonte='Source', rot={'evite': "Don't", 'faca': 'Do', 'evite-faca': "Don't → Do"},
            hist=['Version', 'Date', 'Description of the change', 'Owner', 'Template published by VDSE.', '[YYYY-MM-DD]', '[Adaptation for the organization]', '[name]'],
            aprov=['Role', 'Name', 'Signature', 'Date', 'Prepared by', 'Reviewed by', 'Approved by'],
            reg_gerado='Record produced', exigido='Required from', recomendado='recommended',
            rodape_md='{c} · {t} · VDSE template {v}, December 2026. © 2026 {a}.',
            lic_longa='Licensed under {n}: {u}. It may be copied, adapted and shared for non-commercial purposes, with credit to the author, a link to the license and an indication of the changes. For commercial use, contact the author.',
            origem='Source', pagina_de='page <span class="pageNumber"></span> of <span class="totalPages"></span>',
            pacote_pops='SOPs', pacote_mod='templates', lic_arq='LICENSE.txt',
            lic_txt='VDSE · Procedures, version {v} (December 2026)\n© 2026 {a}\n\nAll content in this package (the six SOPs, in Markdown and PDF, and the eight templates) is licensed under\n{n}\n{u}\n\nYou may copy, adapt and share it for non-commercial purposes, with credit to the author, a link to the license\nand an indication of the changes. For commercial use, contact the author: tecosodre@aboutdigital.com.br\n\nSource: {o}\n'),
 'es': dict(dir='es/', h='es-419', cod='POP', zip=f'VDSE-Procedimientos-v{VERSAO}-es.zip', suf='-es', pagina='es/procedimentos.html',
            lic_nome='Creative Commons Atribución-NoComercial 4.0 Internacional (CC BY-NC 4.0)', lic_url='https://creativecommons.org/licenses/by-nc/4.0/deed.es',
            tipo='Procedimiento Operativo Estándar (POP)', sobre='Procedimiento Operativo Estándar', sobre_vdse='Procedimiento Operativo Estándar del VDSE',
            lic_curta='puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor', licenca='Licencia',
            lic_pdf='uso no comercial, con crédito al autor',
            agentes=['Instrucciones para agentes de código:', '- Complete los campos entre corchetes con datos de la organización; no invente nombres, plazos ni metas.',
                     '- Mantenga la matriz de trazabilidad coherente con los pasos: cada paso genera un registro.',
                     '- No cite una cláusula o un control de norma sin verificar la fuente oficial.',
                     '- Mantenga el crédito y la licencia CC BY-NC 4.0 en el pie e indique los cambios realizados.'],
            controle='Control del documento', campo='Campo', valor='Valor',
            ctrl=['Código', '{c} (sustitúyalo por el código de su organización)', 'Título', 'Proceso en la escala VDSE', 'Versión de la plantilla VDSE', 'Versión en la organización',
                  'Dueño del proceso', '[nombre y cargo]', 'Nivel de madurez declarado', 'Vigente desde', '[AAAA-MM-DD]', 'Próxima revisión', 'Clasificación', '[uso interno]'],
            s=['Objetivo', 'Alcance', 'Términos y definiciones', 'Roles y responsabilidades', 'Entradas', 'Procedimiento', 'Criterios de salida',
               'Exigencias por nivel de madurez', 'Registros y evidencias', 'Indicadores', 'Matriz de trazabilidad', 'Plantillas relacionadas',
               'Casos reales relacionados', 'Aviso sobre certificación', 'Normas y referencias', 'Historial de revisiones', 'Aprobación'],
            papeis=['Rol', 'Quién', 'Nombre en la organización', 'Ejecuta', 'Aprueba', 'Audita'],
            niv_intro='Cumpla las exigencias hasta el nivel declarado del equipo en este proceso. Las de los niveles superiores forman el plan de evolución. El nivel 1 es el punto de partida y no tiene procedimiento.',
            reg=['Registro', 'Contenido', 'Dónde se guarda', 'Retención', 'Responsable', '[sistema o carpeta]', '[plazo]', '[rol]'],
            ind=['Indicador', 'Meta', 'Frecuencia', 'Responsable', '[definir]', '[mensual]', '[rol]'], meta=r'\(meta ([^)]*)\)',
            mat=['Paso', 'Registro generado', 'Norma y cláusula o control', 'A partir del nivel'],
            mat_nota='Títulos de cláusulas en traducción libre. El texto de las normas es pago y debe consultarse en la edición oficial.',
            arquivo='archivo', em='en', casos_intro='Casos públicos con fuente verificada, de la sección Qué hacer y qué evitar ({u}). Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.',
            passo='paso', passos='pasos', licao='Lección', fonte='Fuente', rot={'evite': 'Evita', 'faca': 'Haz', 'evite-faca': 'Evita → Haz'},
            hist=['Versión', 'Fecha', 'Descripción del cambio', 'Responsable', 'Plantilla publicada por el VDSE.', '[AAAA-MM-DD]', '[Adaptación para la organización]', '[nombre]'],
            aprov=['Rol', 'Nombre', 'Firma', 'Fecha', 'Elaborado por', 'Revisado por', 'Aprobado por'],
            reg_gerado='Registro generado', exigido='Exigido a partir del', recomendado='recomendado',
            rodape_md='{c} · {t} · plantilla VDSE {v}, diciembre de 2026. © 2026 {a}.',
            lic_longa='Con licencia {n}: {u}. Puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor, enlace a la licencia e indicación de los cambios. Para uso comercial, contacte al autor.',
            origem='Origen', pagina_de='página <span class="pageNumber"></span> de <span class="totalPages"></span>',
            pacote_pops='POP', pacote_mod='plantillas', lic_arq='LICENCIA.txt',
            lic_txt='VDSE · Procedimientos, versión {v} (diciembre de 2026)\n© 2026 {a}\n\nTodo el contenido de este paquete (los seis POP, en Markdown y PDF, y las ocho plantillas) tiene la licencia\n{n}\n{u}\n\nPuede copiarlo, adaptarlo y compartirlo con fines no comerciales, con crédito al autor, enlace a la licencia\ne indicación de los cambios. Para uso comercial, contacte al autor: tecosodre@aboutdigital.com.br\n\nOrigen: {o}\n'),
}

def tabela_i18n(lg):
    p = os.path.join(RAIZ, 'tools', 'i18n', f'procedimentos.{lg}.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

def rotulos(lg):
    if lg == 'pt':
        return ROTULOS_PT
    tab = tabela_i18n(lg); t = lambda x: tab.get(x, x).strip()
    return {k: ([t(x) for x in v] if isinstance(v, list) else t(v)) for k, v in ROTULOS_PT.items()}

def slug(t):
    t = unicodedata.normalize('NFD', t)
    t = ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^A-Za-z0-9]+', '-', t).strip('-')

def extrair(lg):
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8782), functools.partial(Q, directory=SITE))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    js = open(os.path.join(RAIZ, 'tools', 'pops', 'extrair.js'), encoding='utf-8').read()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1366, 'height': 900})
        pg.goto(f'http://127.0.0.1:8782/{TX[lg]["pagina"]}', wait_until='networkidle'); pg.wait_for_timeout(800)
        d = pg.evaluate(js, rotulos(lg))
        tpl = pg.evaluate('() => (typeof PROC_TPL !== "undefined") ? PROC_TPL : null')
        b.close()
    srv.shutdown()
    d['tpl'] = tpl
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

def casos_do_pop(pop, lg):
    """Casos da seção Faça e Evite ligados a este POP (site/procedimentos/casos.json), no idioma."""
    p = os.path.join(SITE, 'procedimentos', 'casos.json')
    if not os.path.exists(p):
        return []
    def T(c, k):
        if lg != 'pt':
            v = c.get('i18n', {}).get(lg, {}).get(k)
            if v:
                return v
        v = c.get(k); return v['pt'] if isinstance(v, dict) else v
    def fonte(c):
        if lg != 'pt':
            r = c.get('i18n', {}).get(lg, {}).get('fontes_rotulos')
            if r:
                return r[0]
        return c['fontes'][0]['rotulo']
    out = []
    for c in json.load(open(p, encoding='utf-8'))['casos']:
        for q in c['pops']:
            if q['pop'] == pop and c['local'] == 'procedimentos':
                out.append({'id': c['id'], 'rot': TX[lg]['rot'][c['rotulo']], 'titulo': T(c, 'titulo'), 'passos': q['passos'],
                            'licao': T(c, 'licao'), 'fonte': fonte(c), 'url': c['fontes'][0]['url']})
    return out

def documento(P, n, refs, aviso, lg, modelos):
    x = TX[lg]
    sub, lista = renumerar(P, refs, aviso)
    codigo = f'VDSE-{x["cod"]}-{n:02d}'
    dim = ' · '.join(y.strip().capitalize() for y in re.sub(r'^[A-Z]{3}-\d+\s*·\s*', '', P['sobre']).split('·'))
    url = f'{BASE}/{x["pagina"]}#{P["id"]}'
    D = {'codigo': codigo, 'titulo': P['titulo'], 'dim': dim, 'url': url, 'n': n, 'lg': lg}
    D['secoes'] = []
    S = D['secoes'].append; s = x['s']
    S((s[0], [('p', sub(P['objetivo']))]))
    S((s[1], [('p', sub(P['escopo']))]))
    termos = sorted(P['termos'], key=lambda t: t['termo'].lower())
    S((s[2], [('dl', [(t['termo'][:1].upper() + t['termo'][1:], t['def']) for t in termos])]))
    pp = x['papeis']; nm = x['ctrl'][7]
    S((s[3], [('table', pp[:3], [[pp[3], P['papeis'].get('EXECUTA', '').rstrip('.'), nm], [pp[4], P['papeis'].get('APROVA', '').rstrip('.'), nm],
                                  [pp[5], P['papeis'].get('AUDITA', '').rstrip('.'), nm]])]))
    S((s[4], [('ul', [sub(y) for y in partes(P['papeis'].get('ENTRADAS', ''))])]))
    passos = []
    for i, ps in enumerate(P['passos']):
        m = P['matriz'][i] if i < len(P['matriz']) else ['', '', '', '']
        passos.append((ps['rotulo'], sub(ps['texto']), m[1], m[3]))
    S((s[5], [('passos', passos)]))
    S((s[6], [('ul', [sub(y) for y in partes(P['criterios'])])]))
    niv = [(nv['nivel'], [(sub(i['texto']), i['recomendado']) for i in nv['itens']]) for nv in P['niveis']]
    S((s[7], [('p', x['niv_intro']), ('niveis', niv)]))
    r = x['reg']
    S((s[8], [('table', r[:5], [[g['nome'], sub(g['texto']).rstrip('.'), r[5], r[6], r[7]] for g in P['registros']])]))
    ind = x['ind']
    def im(t):
        mm = re.search(x['meta'], t)
        return (t[:mm.start()].strip(), mm.group(1)) if mm else (t, ind[4])
    S((s[9], [('table', ind[:4], [[sub(a), b, ind[5], ind[6]] for a, b in map(im, P['indicadores'])])]))
    S((s[10], [('table', x['mat'], P['matriz']), ('p', x['mat_nota'])]))
    mods = []
    for m in [y.strip() for y in P['modelos'].split('·') if y.strip()]:
        arq = modelos.get(m)
        mods.append((m, f'{BASE}/{x["pagina"]}#modelos' if arq else '', arq or ''))
    S((s[11], [('modelos', mods)]))
    casos = casos_do_pop(POPS_COD[n - 1], lg)
    if casos:
        S((s[12], [('p', x['casos_intro'].format(u=f'{BASE}/{x["pagina"]}#faca-evite')), ('casos', casos)]))
    S((s[13], [('p', sub(aviso))]))
    S((s[14], [('p', sub(P['normas'])), ('refs', lista)]))
    h = x['hist']
    S((s[15], [('table', h[:4], [[f'VDSE {VERSAO}', DATA, h[4], AUTOR], ['[1.0]', h[5], h[6], h[7]]])]))
    a = x['aprov']
    S((s[16], [('table', a[:4], [[a[4], '', '', ''], [a[5], '', '', ''], [a[6], '', '', '']])]))
    return D

POPS_COD = [f'POP-0{i}' for i in range(1, 7)]

def controle(D):
    c = TX[D['lg']]['ctrl']
    return [[c[0], c[1].format(c=D['codigo'])], [c[2], D['titulo']], [c[3], D['dim']], [c[4], VERSAO], [c[5], '[x.y]'],
            [c[6], c[7]], [c[8], '[2 | 3 | 4 | 5]'], [c[9], c[10]], [c[11], c[10]], [c[12], c[13]]]

def md_tabela(cab, linhas):
    esc = lambda c: str(c).replace('|', '\\|')
    return '\n'.join(['| ' + ' | '.join(cab) + ' |', '|' + '---|' * len(cab)] + ['| ' + ' | '.join(esc(c) for c in l) + ' |' for l in linhas])

def para_md(D):
    x = TX[D['lg']]
    L = ['---', f'documento: {D["codigo"]}', f'titulo: "{D["titulo"]}"', f'tipo: {x["tipo"]}',
         f'versao_do_modelo: "{VERSAO}"', f'data: {DATA}', f'idioma: {x["h"]}', f'origem: {D["url"]}',
         'licenca: CC BY-NC 4.0', f'licenca_url: {x["lic_url"]}', f'autor: "{AUTOR}"', '---', '',
         '<!--', f'VDSE · {D["codigo"]} · {D["titulo"]}'] + x['agentes'] + ['-->', '',
         f'# {D["codigo"]} · {D["titulo"]}', '', f'{x["sobre_vdse"]} · {D["dim"]}', '',
         f'> {x["licenca"]} [CC BY-NC 4.0]({x["lic_url"]}): {x["lic_curta"]}.', '',
         f'## {x["controle"]}', '', md_tabela([x['campo'], x['valor']], controle(D)), '']
    for i, (tit, blocos) in enumerate(D['secoes'], 1):
        L += [f'## {i}. {tit}', '']
        for tipo, *dados in blocos:
            if tipo == 'p': L += [dados[0], '']
            elif tipo == 'ul': L += [f'- {y}' for y in dados[0]] + ['']
            elif tipo == 'dl': L += [f'- **{a}.** {b}' for a, b in dados[0]] + ['']
            elif tipo == 'table': L += [md_tabela(dados[0], dados[1]), '']
            elif tipo == 'passos':
                for k, (rot, txt, reg, niv) in enumerate(dados[0], 1):
                    L.append(f'{k}. **{rot}.** {txt}  ')
                    L.append(f'   {x["reg_gerado"]}: {reg}. {x["exigido"]} {niv.lower()}.' if reg else '')
                L.append('')
            elif tipo == 'niveis':
                for nome, itens in dados[0]:
                    L += [f'### {nome}', ''] + [f'- [ ] {t}' + (f' *({x["recomendado"]})*' if r else '') for t, r in itens] + ['']
            elif tipo == 'modelos':
                L += [f'- {m}' + (f' · {x["arquivo"]} `{a}`, {x["em"]} {u}' if a else '') for m, u, a in dados[0]] + ['']
            elif tipo == 'casos':
                for c in dados[0]:
                    L.append(f'- **{c["rot"]} · {c["titulo"]}** ({c["id"]}, {x["passos"] if len(c["passos"]) > 1 else x["passo"]} {", ".join(map(str, c["passos"]))}). '
                             + (f'{x["licao"]}: {c["licao"]} ' if c['licao'] else '') + f'{x["fonte"]}: {c["fonte"]} {c["url"]}')
                L.append('')
            elif tipo == 'refs':
                L += [f'{n}. {r["texto"]} {r["url"]}'.strip() for n, r in dados[0]] + ['']
    L += ['---', '', x['rodape_md'].format(c=D['codigo'], t=D['titulo'], v=VERSAO, a=AUTOR),
          x['lic_longa'].format(n=x['lic_nome'], u=x['lic_url']), f'{x["origem"]}: {D["url"]}', '']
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
    x = TX[D['lg']]; e = html.escape
    def tabela(cab, linhas, cls=''):
        return f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{e(c)}</th>' for c in cab) + '</tr></thead><tbody>' + \
               ''.join('<tr>' + ''.join(f'<td>{e(str(c))}</td>' for c in l) + '</tr>' for l in linhas) + '</tbody></table>'
    H = [f'<!doctype html><html lang="{x["h"]}"><head><meta charset="utf-8"><title>{e(D["codigo"])} · {e(D["titulo"])}</title>',
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Source+Serif+4:opsz,wght@8..60,500&display=swap" rel="stylesheet">',
         f'<style>{CSS}</style></head><body>',
         f'<div class="capa"><div><div class="sobre">{x["sobre"]} · VDSE {VERSAO}</div>'
         f'<h1>{e(D["codigo"])} · {e(D["titulo"])}</h1><div class="sub">{e(D["dim"])}</div><div class="sub">{x["licenca"]} <a href="{x["lic_url"]}">CC BY-NC 4.0</a>: {x["lic_pdf"]}.</div></div>'
         f'<img src="data:image/png;base64,{logo}" alt="About Digital"></div>',
         f'<h2>{x["controle"]}</h2>', tabela([x['campo'], x['valor']], controle(D), 'ctrl')]
    for i, (tit, blocos) in enumerate(D['secoes'], 1):
        H.append(f'<h2>{i}. {e(tit)}</h2>')
        for tipo, *dados in blocos:
            if tipo == 'p': H.append(f'<p>{e(dados[0])}</p>' if tit != x['s'][13] else f'<p class="box">{e(dados[0])}</p>')
            elif tipo == 'ul': H.append('<ul>' + ''.join(f'<li>{e(y)}</li>' for y in dados[0]) + '</ul>')
            elif tipo == 'dl': H.append('<dl>' + ''.join(f'<dt>{e(a)}.</dt> <dd>{e(b)}</dd>' for a, b in dados[0]) + '</dl>')
            elif tipo == 'table': H.append(tabela(dados[0], dados[1]))
            elif tipo == 'passos':
                for k, (rot, txt, reg, niv) in enumerate(dados[0], 1):
                    H.append(f'<div class="passo"><b>{k}. {e(rot)}.</b> {e(txt)}' + (f'<br><span class="reg">{x["reg_gerado"]}: {e(reg)} · {x["exigido"].lower()} {e(niv.lower())}</span>' if reg else '') + '</div>')
            elif tipo == 'niveis':
                H.append('<div class="niv">' + ''.join(f'<div><h3>{e(nome)}</h3><ul>' + ''.join(f'<li>☐ {e(t)}' + (f' <span class="rec">{x["recomendado"]}</span>' if r else '') + '</li>' for t, r in itens) + '</ul></div>' for nome, itens in dados[0]) + '</div>')
            elif tipo == 'modelos':
                H.append('<ul>' + ''.join(f'<li>{e(m)}' + (f' · <code>{e(a)}</code>' if a else '') + '</li>' for m, u, a in dados[0]) + '</ul>')
            elif tipo == 'casos':
                H.append('<ul>' + ''.join(f'<li><b>{e(c["rot"])} · {e(c["titulo"])}</b> ({e(c["id"])}, {x["passos"] if len(c["passos"]) > 1 else x["passo"]} {", ".join(map(str, c["passos"]))}). '
                                          + (f'{x["licao"]}: {e(c["licao"])} ' if c['licao'] else '') + f'{x["fonte"]}: <a href="{e(c["url"])}">{e(c["fonte"])}</a></li>' for c in dados[0]) + '</ul>')
            elif tipo == 'refs':
                H.append('<ol>' + ''.join(f'<li value="{n}">{e(r["texto"])} <a href="{e(r["url"])}">{e(r["url"])}</a></li>' for n, r in dados[0]) + '</ol>')
    H.append(f'<div class="lic">{e(x["rodape_md"].format(c=D["codigo"], t=D["titulo"], v=VERSAO, a=AUTOR))}<br>'
             f'{e(x["lic_longa"].format(n=x["lic_nome"], u=x["lic_url"]))}<br>{x["origem"]}: <a href="{e(D["url"])}">{e(D["url"])}</a></div>')
    H.append('</body></html>')
    return ''.join(H)

RODAPE = ("<div style=\"font:7.5pt Arial,sans-serif;color:#686C6F;width:100%;padding:0 18mm;display:flex;justify-content:space-between\">"
          "<span>{cod} · {tit} · VDSE {v} · CC BY-NC 4.0</span><span>{pag}</span></div>")

def modelos_do_idioma(lg, tpl):
    """{nome do modelo no idioma: caminho do arquivo}; em en/es grava os modelos traduzidos a partir da página."""
    if lg == 'pt':
        return {n: os.path.join(RAIZ, p) for n, p in MODELOS_PT.items()}, MODELOS_PT
    pasta = os.path.join(RAIZ, 'procedimentos', 'templates', lg)
    os.makedirs(pasta, exist_ok=True)
    abs_, rel = {}, {}
    for t in tpl:
        nome = os.path.basename(t['path'])
        destino = os.path.join(pasta, nome)
        open(destino, 'w', encoding='utf-8', newline='\n').write(t['body'].rstrip('\n') + '\n')
        abs_[t['title']] = destino; rel[t['title']] = f'procedimentos/templates/{lg}/{nome}'
    return abs_, rel

def gerar(lg, logo):
    x = TX[lg]
    d = extrair(lg)
    assert len(d['pops']) == 6 and d['aviso'], f'extração incompleta ({lg})'
    saida = os.path.join(SITE, 'procedimentos', 'downloads', x['dir'].rstrip('/')) if x['dir'] else os.path.join(SITE, 'procedimentos', 'downloads')
    espelho = os.path.join(RAIZ, 'procedimentos', 'pops', x['dir'].rstrip('/')) if x['dir'] else os.path.join(RAIZ, 'procedimentos', 'pops')
    os.makedirs(saida, exist_ok=True); os.makedirs(espelho, exist_ok=True)
    mod_abs, mod_rel = modelos_do_idioma(lg, d['tpl'] or [])
    man = {'pops': {}, 'zip': x['zip']}
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for n, P in enumerate(d['pops'], 1):
            D = documento(P, n, d['refs'], d['aviso'], lg, mod_rel)
            nome = ARQ_PT[P['id']] if lg == 'pt' else slug(P['titulo'])
            base = f'VDSE-{x["cod"]}-{n:02d}-{nome}-v{VERSAO}{x["suf"]}'
            md = para_md(D)
            for pasta in (saida, espelho):
                open(os.path.join(pasta, base + '.md'), 'w', encoding='utf-8', newline='\n').write(md)
            pg.set_content(para_html(D, logo), wait_until='networkidle'); pg.evaluate('document.fonts.ready')
            pdf = os.path.join(saida, base + '.pdf')
            pg.pdf(path=pdf, format='A4', print_background=True, display_header_footer=True, header_template='<span></span>',
                   footer_template=RODAPE.format(cod=D['codigo'], tit=html.escape(D['titulo']), v=VERSAO, pag=x['pagina_de']),
                   margin={'top': '18mm', 'bottom': '18mm', 'left': '18mm', 'right': '18mm'})
            man['pops'][P['id']] = {'md': base + '.md', 'pdf': base + '.pdf'}
            print('ok', lg, base, os.path.getsize(pdf) // 1024, 'KB')
        b.close()
    z = os.path.join(saida, x['zip'])
    raiz = x['zip'][:-4] + '/'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as Z:
        for pid, f in man['pops'].items():
            for k in ('md', 'pdf'):
                Z.write(os.path.join(saida, f[k]), raiz + x['pacote_pops'] + '/' + f[k])
        for nome, caminho in mod_abs.items():
            Z.write(caminho, raiz + x['pacote_mod'] + '/' + (MODELOS_PT[nome] if lg == 'pt' else os.path.basename(caminho)))
        Z.writestr(raiz + x['lic_arq'], x['lic_txt'].format(v=VERSAO, a=AUTOR, n=x['lic_nome'], u=x['lic_url'], o=f'{BASE}/{x["pagina"]}'))
    json.dump(man, open(os.path.join(saida, 'manifesto.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print('ok', lg, x['zip'], os.path.getsize(z) // 1024, 'KB')

def main():
    logo = base64.b64encode(open(os.path.join(RAIZ, 'tools', 'pops', 'logo-about-digital.png'), 'rb').read()).decode()
    for lg, x in TX.items():
        if os.path.exists(os.path.join(SITE, x['pagina'])):
            gerar(lg, logo)

if __name__ == '__main__':
    main()
