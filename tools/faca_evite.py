"""Seção "Faça e Evite" (casos reais verificados) nos Procedimentos, com reflexos na Maturidade e no Framework.

Passo 1, só quando o arquivo de pesquisa mudar:
  python tools/faca_evite.py --md "<caminho>/VDSE-casos-reais-faca-evite.md"
  Lê o catálogo (seções 5, 6.3, 7, 10 e 11 do arquivo) e grava site/procedimentos/casos.json.
Passo 2, sempre (idempotente):
  python tools/faca_evite.py
  A partir do casos.json, injeta em português:
  - procedimentos.html: seção #faca-evite (síntese por POP, filtros, 38 cards, fontes), item no menu,
    bloco "Casos relacionados" em cada POP e entradas "Caso" na busca;
  - maturidade.html: linha "Por que importa" em cada dimensão;
  - index.html: casos amplos nas seções Evidências, IA e Confiança;
  - busca (VDSE_IDX) das quatro páginas em português.
Os filtros guardam o estado num <style> do <head>, fora do conteúdo que o motor da página redesenha.
"""
import os, re, sys, json, html

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
JSONP = os.path.join(SITE, 'procedimentos', 'casos.json')
DATA_VERIF = '2026-12-01'
E = html.escape

POPS = {'POP-01': ('pop-ambientes', 'Ambientes', ['Inventariar', 'Separar e restringir', 'Configurar por variáveis', 'Provisionar por código', 'Preparar dados de teste', 'Verificar paridade', 'Testar a recuperação', 'Revisar e corrigir']),
        'POP-02': ('pop-codificacao', 'Codificação e revisão', ['Abrir branch curto', 'Implementar', 'Verificar antes do pedido', 'Abrir o pull request', 'Revisar', 'Resolver e aprovar', 'Integrar']),
        'POP-03': ('pop-mudancas', 'Gestão de mudanças', ['Registrar', 'Classificar', 'Avaliar impacto e risco', 'Planejar a reversão', 'Aprovar', 'Executar pelo pipeline', 'Verificar o resultado', 'Fechar e aprender']),
        'POP-04': ('pop-pipeline', 'Pipeline de CI/CD', ['Definir o pipeline como código', 'Commit', 'Build', 'Integração', 'Homologação', 'Aprovação', 'Produção', 'Guardar as evidências']),
        'POP-05': ('pop-release', 'Release e reversão', ['Definir versão e conteúdo', 'Confirmar a liberação', 'Preparar a reversão', 'Implantar sem expor', 'Ampliar', 'Reverter se necessário', 'Comunicar', 'Limpar']),
        'POP-06': ('pop-fluxo', 'Fluxo upstream e downstream', ['Mapear o fluxo', 'Limitar o trabalho em andamento', 'Puxar o trabalho', 'Registrar datas', 'Medir', 'Analisar a restrição', 'Ajustar limites'])}
DIMS = {'01': ('produto', 'Produto e requisitos'), '02': ('arquitetura', 'Arquitetura'), '03': ('design', 'Design e design system'),
        '04': ('qualidade', 'Qualidade e testes'), '05': ('seguranca', 'Segurança'), '06': ('privacidade', 'Privacidade'),
        '07': ('ambientes', 'Ambientes'), '08': ('entrega', 'Entrega e release'), '09': ('observabilidade', 'Observabilidade'),
        '10': ('dados', 'Dados e evidências'), '11': ('ia', 'IA e agentes'), '12': ('governanca', 'Governança e custo')}
ROT = {'evite': 'Evite', 'faca': 'Faça', 'evite-faca': 'Evite → Faça'}
AMPLOS = ['C19', 'C34', 'C35', 'C36', 'C37', 'C38']
PENDENCIAS = {  # só as que o próprio arquivo de pesquisa lista (seção 10, "Pendências que restam")
    'C14': 'o comunicado oficial foi removido do endereço original; a fonte usada é a reprodução verificada.',
    'C23': 'falta abrir o guia de hardening do GitHub citado pela CISA.',
    'C27': 'falta a manifestação da Replit no próprio domínio.',
    'C35': 'os volumes do inquérito sobre as causas ainda não foram publicados.',
}
for _c in ['C01', 'C02', 'C15', 'C17', 'C19', 'C34']:
    PENDENCIAS[_c] = 'o PDF da fonte foi aberto, mas o texto ainda não foi extraído e conferido.'
# "Por que importa" na Maturidade: 1 a 3 casos por dimensão, a partir da matriz 6.2 do arquivo
PORQUE = {'produto': ['C11', 'C36'], 'arquitetura': ['C07', 'C37'], 'design': ['C38'], 'qualidade': ['C02', 'C03', 'C41'],
          'seguranca': ['C15', 'C17', 'C20'], 'privacidade': ['C14', 'C16', 'C29'], 'ambientes': ['C12', 'C13', 'C27'],
          'entrega': ['C01', 'C02', 'C39'], 'observabilidade': ['C06', 'C09', 'C42'], 'dados': ['C33', 'C35', 'C36'],
          'ia': ['C27', 'C30', 'C34'], 'governanca': ['C10', 'C19', 'C37']}
FRAMEWORK = {'evidencias': ['C36', 'C35'], 'ia': ['C34', 'C33'], 'confianca': ['C19']}
NEUTRO = 'O VDSE não tem parceria comercial com fornecedores. Ferramentas são citadas pelo que fazem ou pelo que falhou.'

# ---------------------------------------------------------------- passo 1: arquivo de pesquisa -> casos.json
def ler_md(path):
    t = open(path, encoding='utf-8').read()
    fontes = dict((u.strip(), lab.strip()) for lab, u in re.findall(r'^\d+\. (.+?): (https?://\S+)$', t.split('## 11.')[1], re.M))
    ferr = {}
    for nome, casos in re.findall(r'^\| ([^|]+?) \| ([^|]*C\d\d[^|]*) \| (?:Coberta|Parcial)', t.split('### 6.3')[1].split('\n---\n')[0], re.M):
        for c in re.findall(r'C\d\d', casos):
            ferr.setdefault(c, []).append(nome.strip())
    cat = t.split('## 5. Catálogo verificado')[1].split('## 6.')[0]
    blocos = re.split(r'\n(?=\*\*C\d\d · )', cat)
    casos = []
    for b in blocos:
        m = re.match(r'\*\*(C\d\d) · (Evite → Faça|Evite \(evidência\)|Faça \(evidência\)|Evite|Faça) · (.+?)\*\*', b)
        if not m:
            continue
        cid, rot, titulo = m.groups()
        campos, atual = {}, None
        for ln in b.split('\n')[1:]:
            mm = re.match(r'- \*\*(.+?)\*\*\s*(.*)$', ln)
            if mm:
                atual = mm.group(1).rstrip('.').rstrip(':')
                campos[atual] = {'txt': mm.group(2).strip(), 'itens': []}
            elif atual and re.match(r'\s+- ', ln):
                campos[atual]['itens'].append(re.sub(r'^\s+- ', '', ln).strip())
        get = lambda *ks: next((campos[k] for k in campos for kk in ks if k.startswith(kk)), {'txt': '', 'itens': []})
        aconteceu = get('O que aconteceu', 'O que descreve')
        corr = get('O que foi corrigido', 'O que funcionou')
        corr_rot = next((k for k in campos if k.startswith('O que foi corrigido') or k.startswith('O que funcionou')), '')
        licao = re.sub(r'\s*\(pendente:[^)]*\)', '', get('Lição')['txt']).strip()
        onde = get('Onde fica')['txt']
        fonte = get('Fonte')['txt']
        urls = re.findall(r'https?://[^\s·]+', fonte)
        grau = (re.search(r'Grau (.+?)\.?$', fonte) or [None, ''])[1]
        pops = []
        for pm in re.finditer(r'POP-0(\d)(.*?)(?=POP-0\d|Dimens|dimens|Maturidade|Playbook|Framework|$)', onde):
            nums = []
            for a, b2 in re.findall(r'(\d+) a (\d+)', pm.group(2)):
                nums += list(range(int(a), int(b2) + 1))
            nums += [int(x) for x in re.findall(r'\b(\d)\b', re.sub(r'\d+ a \d+', '', pm.group(2)))]
            pops.append({'pop': f'POP-0{pm.group(1)}', 'passos': sorted(set(nums))})
        dims = sorted(set(re.findall(r'\b(\d\d)\b', ' '.join(re.findall(r'[Dd]imens(?:ão|ões) ([\d e,]+)', onde)))))
        outros = [s.strip().rstrip('.') for s in re.split(r'\.\s+', onde) if re.search(r'Playbook|Framework|harness', s)]
        evid = 'evidência' in rot
        rk = {'Evite → Faça': 'evite-faca', 'Faça': 'faca', 'Faça (evidência)': 'faca'}.get(rot, 'evite')
        ano = (re.search(r'\b(19|20)\d\d\b', titulo) or [None])[0]
        casos.append({
            'id': cid, 'rotulo': rk, 'evidencia': evid,
            'local': 'framework-maturidade' if cid in AMPLOS else 'procedimentos',
            'titulo': {'pt': titulo, 'en': '', 'es': ''}, 'ano': int(ano) if ano else None,
            'confianca': grau, 'resumo': {'pt': ' '.join([aconteceu['txt']] + aconteceu['itens']).strip(), 'en': '', 'es': ''},
            'resumo_itens': aconteceu['itens'], 'resumo_intro': aconteceu['txt'],
            'correcao': {'pt': ' '.join([corr['txt']] + corr['itens']).strip(), 'en': '', 'es': ''},
            'correcao_titulo': corr_rot, 'correcao_itens': corr['itens'], 'correcao_intro': corr['txt'],
            'licao': {'pt': licao, 'en': '', 'es': ''},
            'pops': pops, 'dimensoes': dims, 'outros_lugares': outros,
            'ferramentas': ferr.get(cid, []),
            'fontes': [{'url': u, 'rotulo': fontes.get(u, re.sub(r'^https?://(www\.)?', '', u).split('/')[0]),
                        'verificado_em': DATA_VERIF, 'papel': 'principal' if i == 0 else 'apoio'} for i, u in enumerate(urls)],
            'pendencia': PENDENCIAS.get(cid, ''),
        })
    sint = {}
    s7 = t.split('## 7.')[1].split('## 8.')[0].split('\n---\n')[0]
    for pm in re.finditer(r'\*\*(POP-0\d)[^*]*\*\*\n(.*?)(?=\n\*\*POP-0\d|\Z)', s7, re.S):
        d = {}
        for lm in re.finditer(r'- \*\*(Faça|Evite|Lacuna):\*\*\s*(.*?)(?=\n- \*\*|\Z)', pm.group(2), re.S):
            corpo = lm.group(2).strip()
            itens = [re.sub(r'^\s*- ', '', x).strip().rstrip(';').rstrip('.') for x in corpo.split('\n') if x.strip().startswith('-')]
            d[lm.group(1)] = itens or [corpo.rstrip('.')]
        sint[pm.group(1)] = d
    return {'versao': '1.4', 'gerado_de': 'VDSE · Faça e Evite: casos reais verificados (2ª revisão, 1º de dezembro de 2026)',
            'licenca': 'CC BY-NC 4.0 · https://creativecommons.org/licenses/by-nc/4.0/',
            'aviso': NEUTRO, 'casos': casos, 'sintese_por_pop': sint}

# ---------------------------------------------------------------- passo 2: páginas
def cab_titulo(c):
    return c['titulo']['pt']

def chip(c, escuro=False):
    cor = {'evite': 'background: #F2E8DC; color: #8A4416', 'faca': 'background: #3B4045; color: #FFFFFF', 'evite-faca': 'background: #E9E4DC; color: #24282C'}[c['rotulo']]
    ev = ' · evidência' if c['evidencia'] else ''
    return f'<span class="fe-chip" style="{cor}">{ROT[c["rotulo"]]}{ev}</span>'

def nz(t):
    import unicodedata
    t = unicodedata.normalize('NFD', str(t).lower())
    return re.sub(r'\s+', ' ', ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn')).strip()

def card(c, num):
    pops = ' '.join(p['pop'] for p in c['pops'])
    passos = ' '.join(f'{p["pop"]}-{n}' for p in c['pops'] for n in p['passos'])
    dims = ' '.join('d' + d for d in c['dimensoes'])
    ferr = ' '.join(re.sub(r'[^a-z0-9]+', '-', f.lower()).strip('-') for f in c['ferramentas'])
    busca = E(nz(' '.join([c['id'], c['titulo']['pt'], c['resumo']['pt'], c['correcao']['pt'], c['licao']['pt'], ' '.join(c['ferramentas']), ' '.join(f['rotulo'] for f in c['fontes'])])))
    H = [f'<article class="caso" id="caso-{c["id"].lower()}" data-rot="{c["rotulo"]}" data-pops="{pops}" data-passos="{passos}" data-dims="{dims}" data-ferr="{ferr}" data-busca="{busca}">',
         f'<div class="fe-topo">{chip(c)}<span class="fe-id">{c["id"]} · fonte grau {E(c["confianca"])}</span></div>',
         f'<h4>{E(cab_titulo(c))}</h4>']
    rot_res = 'O que descreve' if c['rotulo'] == 'faca' else 'O que aconteceu'
    if c['resumo_itens']:
        H.append(f'<p class="fe-rot">{rot_res}</p>')
        if c['resumo_intro']:
            H.append(f'<p>{E(c["resumo_intro"])}</p>')
        H.append('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in c['resumo_itens']) + '</ul>')
    elif c['resumo_intro']:
        H.append(f'<p><b>O que aconteceu.</b> {E(c["resumo_intro"])}</p>' if c['rotulo'] != 'faca' else f'<p>{E(c["resumo_intro"])}</p>')
    if c['correcao_titulo']:
        H.append(f'<p class="fe-rot">{E(c["correcao_titulo"])}</p>')
        if c['correcao_intro']:
            H.append(f'<p>{E(c["correcao_intro"])}</p>')
        if c['correcao_itens']:
            H.append('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in c['correcao_itens']) + '</ul>')
    if c['licao']['pt']:
        H.append(f'<p class="fe-licao"><b>Lição.</b> {E(c["licao"]["pt"])}</p>')
    if c['pops']:
        lig = []
        for p in c['pops']:
            pid, nome, passos = POPS[p['pop']]
            ps = ', '.join(f'{n} · {passos[n - 1].lower() if n <= len(passos) else ""}'.rstrip(' ·') for n in p['passos'])
            lig.append(f'<a href="#{pid}">{p["pop"]} {E(nome)}</a>' + (f' (passo{"s" if len(p["passos"]) > 1 else ""} {E(ps)})' if p['passos'] else ''))
        H.append(f'<p class="fe-onde"><b>Onde o VDSE trata deste risco.</b> ' + '; '.join(lig) + '.</p>')
    extra = []
    if c['dimensoes']:
        extra.append('Dimensões da escala: ' + ', '.join(f'<a href="maturidade.html#md-{DIMS[d][0]}">{d} {E(DIMS[d][1])}</a>' for d in c['dimensoes']))
    if c['outros_lugares']:
        extra.append('Também: ' + E('; '.join(c['outros_lugares'])))
    if extra:
        H.append('<p class="fe-meta">' + '. '.join(extra) + '.</p>')
    fs = ' · '.join(f'<a class="cite" href="#fe-f-{num[f["url"]]}">[{num[f["url"]]}]</a> <a href="{E(f["url"])}" target="_blank" rel="noopener">{E(f["rotulo"])} ↗</a>' for f in c['fontes'])
    H.append(f'<p class="fe-fonte"><b>Fonte.</b> {fs}. Conferida em 1º de dezembro de 2026.</p>')
    if c['pendencia']:
        H.append(f'<p class="fe-pend"><b>Pendência de verificação:</b> {E(c["pendencia"])}</p>')
    H.append('</article>')
    return ''.join(H)

CSS = """<style id="vdse-fe-css">
#faca-evite .fe-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(360px,100%),1fr));gap:14px;margin-top:18px}
#faca-evite .caso{background:#FFFFFF;border-radius:10px;padding:18px 20px;display:flex;flex-direction:column;gap:8px;scroll-margin-top:124px}
#faca-evite .caso:target{box-shadow:0 0 0 2px #A9541F}
#faca-evite .caso h4{margin:0;font:600 17px/1.35 'Source Serif 4',Georgia,serif;color:#24282C}
#faca-evite .caso p,#faca-evite .caso li{margin:0;font-size:14.5px;line-height:1.6;color:#3B4045}
#faca-evite .caso ul{margin:0;padding-left:18px;display:flex;flex-direction:column;gap:3px}
#faca-evite .fe-topo{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between}
.fe-chip{display:inline-flex;align-items:center;font:600 12px/1 'Inter',Arial,sans-serif;letter-spacing:.04em;padding:6px 10px;border-radius:999px;white-space:nowrap}
#faca-evite .fe-id{font-size:12px;color:#686C6F}
#faca-evite .fe-rot{font-weight:600;color:#24282C!important}
#faca-evite .fe-licao{color:#24282C!important}
#faca-evite .fe-onde a,#faca-evite .fe-meta a,#faca-evite .fe-fonte a{color:#A9541F}
#faca-evite .fe-meta,#faca-evite .fe-fonte{font-size:13px!important;color:#686C6F!important}
#faca-evite .fe-pend{font-size:13px!important;color:#8A4416!important;background:#F6F4F0;border-radius:6px;padding:6px 9px}
#faca-evite .fe-filtros{display:flex;flex-direction:column;gap:18px;background:#FFFFFF;border-radius:12px;padding:22px 24px;margin-top:22px}
#faca-evite .fx-topo{display:grid;grid-template-columns:minmax(220px,1fr) auto;gap:16px 28px;align-items:end}
@media (max-width:820px){#faca-evite .fx-topo{grid-template-columns:1fr}}
#faca-evite .fx-lab{display:block;font-size:12px;font-weight:600;letter-spacing:.07em;color:#686C6F;margin:0 0 8px}
#faca-evite .fx-busca{width:100%;box-sizing:border-box;min-height:46px;border:0;border-radius:8px;background:#F6F4F0;padding:0 14px;font:400 15px 'Inter',Arial,sans-serif;color:#24282C}
#faca-evite .fx-busca:focus{outline:2px solid #24282C;outline-offset:1px}
#faca-evite .fx-tabs,#faca-evite .fx-chks,#faca-evite .fx-passos{display:flex;flex-wrap:wrap;gap:6px}
#faca-evite .fx-tab,#faca-evite .fx-chk,#faca-evite .fx-passo,#faca-evite .fx-on{display:inline-flex;align-items:center;gap:8px;min-height:42px;padding:0 14px;border:0;border-radius:6px;background:#F6F4F0;color:#24282C;font:600 14px/1.2 'Inter',Arial,sans-serif;cursor:pointer;transition:background .2s,color .2s,opacity .2s}
#faca-evite .fx-tab:hover,#faca-evite .fx-chk:hover,#faca-evite .fx-passo:hover,#faca-evite .fx-pop:hover{background:#ECE8E1}
#faca-evite .fx-n{font-weight:500;color:#686C6F}
#faca-evite .dot{width:8px;height:8px;border-radius:50%;flex:none}
#faca-evite .fx-pops{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px}
#faca-evite .fx-pop{display:flex;flex-direction:column;align-items:flex-start;gap:4px;text-align:left;border:0;border-radius:10px;background:#F6F4F0;padding:12px 14px;cursor:pointer;min-height:92px;transition:background .2s}
#faca-evite .fx-pop .cod{font:600 11.5px/1 'Inter',Arial,sans-serif;letter-spacing:.08em;color:#A9541F}
#faca-evite .fx-pop .nome{font:600 14px/1.3 'Inter',Arial,sans-serif;color:#24282C}
#faca-evite .fx-pop .fx-n{font-size:12.5px;margin-top:auto}
@media (max-width:1100px){#faca-evite .fx-pops{display:flex;overflow-x:auto;scroll-snap-type:x proximity;padding-bottom:4px;scrollbar-width:thin}#faca-evite .fx-pop{flex:0 0 156px;scroll-snap-align:start}}
#faca-evite .fx-passos{display:none}
#faca-evite .fx-passo{font-weight:500;padding:0 13px 0 11px}
#faca-evite .fx-passo .num{font:600 17px/1 'Source Serif 4',Georgia,serif;color:#A9541F;min-width:12px}
#faca-evite .fx-chk{font-weight:500}
#faca-evite .fx-chk .cb{width:16px;height:16px;border-radius:4px;background:#DDD8CF;display:inline-flex;align-items:center;justify-content:center;font-size:11px;line-height:1;color:transparent;flex:none}
#faca-evite .fx-mais{display:none;flex-direction:column;gap:16px}
.fe-mais-on #faca-evite .fx-mais{display:flex}
#faca-evite .fx-abrir{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 12px;margin-left:-12px;border:0;border-radius:6px;background:none;color:#A9541F;font:600 14px 'Inter',Arial,sans-serif;cursor:pointer}
#faca-evite .fx-abrir:hover{background:#F6F4F0}
#faca-evite .fx-abrir .seta{transition:transform .2s}
.fe-mais-on #faca-evite .fx-abrir .seta{transform:rotate(180deg)}
#faca-evite .fx-resumo{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;border-top:1px solid #ECE8E1;padding-top:14px}
#faca-evite #fe-n{font:600 15px 'Inter',Arial,sans-serif;color:#24282C;margin-right:6px}
#faca-evite .fx-on{display:none;min-height:34px;padding:0 10px 0 12px;font-weight:500;font-size:13.5px;background:#24282C;color:#FFFFFF}
#faca-evite .fx-on .x{opacity:.7;font-size:15px}
#faca-evite .fe-txt{font:600 14px/1 'Inter',Arial,sans-serif;background:none;border:0;color:#A9541F;cursor:pointer;padding:8px 4px;min-height:36px;margin-left:auto}
#faca-evite #fe-vazio{display:none;background:#FFFFFF;border-radius:10px;padding:18px 20px;margin-top:18px}
#faca-evite .fe-sint{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr));gap:12px;margin-top:18px}
#faca-evite .fe-sint>div{background:#FFFFFF;border-radius:10px;padding:16px 18px;display:flex;flex-direction:column;gap:6px}
#faca-evite .fe-sint h4{margin:0;font:600 15.5px/1.3 'Inter',Arial,sans-serif}
#faca-evite .fe-sint h4 a{color:#24282C;text-decoration:none}
#faca-evite .fe-sint p,#faca-evite .fe-sint li{margin:0;font-size:14px;line-height:1.55;color:#3B4045}
#faca-evite .fe-sint ul{margin:0;padding-left:18px}
#faca-evite .fe-sint a.cid{color:#A9541F;font-weight:600;text-decoration:none}
#faca-evite .fe-legenda{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr));gap:10px;margin-top:14px}
#faca-evite .fe-legenda p{margin:0;font-size:14px;line-height:1.55;color:#3B4045;background:#FFFFFF;border-radius:8px;padding:10px 12px}
#faca-evite ol.fe-fontes{margin:14px 0 0;padding-left:22px;display:flex;flex-direction:column;gap:5px;font-size:13.5px;line-height:1.55;color:#3B4045}
#faca-evite ol.fe-fontes a{color:#A9541F;word-break:break-word}
.fe-rel{display:flex;flex-direction:column;gap:8px}
.fe-rel>span{font-size:12px;font-weight:600;letter-spacing:.07em;color:#686C6F}
.fe-rel ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px}
.fe-rel li{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap;font-size:14.5px;line-height:1.5}
.fe-rel a{color:#24282C}
.fe-fw{margin:0 auto;max-width:1240px;padding:0 24px 72px}
.fe-fw>div{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(380px,100%),1fr));gap:12px;margin-top:10px}
.fe-fw .fwc{border-radius:10px;padding:16px 18px;background:rgba(127,127,127,.10);display:flex;flex-direction:column;gap:6px}
.fe-fw .fwc h4{margin:0;font:600 16px/1.35 'Source Serif 4',Georgia,serif;color:inherit}
.fe-fw .fwc p{margin:0;font-size:14.5px;line-height:1.6;color:inherit;opacity:.92}
.fe-fw .fwc a{color:inherit}
.fe-fw>span{font-size:12px;font-weight:600;letter-spacing:.08em;opacity:.75}
</style>
<style id="fe-estado"></style>
"""

JS = r"""<script id="vdse-fe-js">
(function(){
var VAZIO=function(){return {rot:'',pop:'',passo:'',dim:[],ferr:[],q:''};};
var S=VAZIO();
var MULTI={dim:'data-dims',ferr:'data-ferr'};
function nz(t){return String(t||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/\s+/g,' ').trim();}
function tem(c,attr,v){return (' '+c.getAttribute(attr)+' ').indexOf(' '+v+' ')>=0;}
function casa(c,ex){
  if(ex!=='rot'&&S.rot&&c.getAttribute('data-rot')!==S.rot)return false;
  if(ex!=='pop'&&S.pop&&!tem(c,'data-pops',S.pop))return false;
  if(ex!=='pop'&&ex!=='passo'&&S.passo&&!tem(c,'data-passos',S.passo))return false;
  for(var k in MULTI){if(ex!==k&&S[k].length&&!S[k].some(function(v){return tem(c,MULTI[k],v);}))return false;}
  if(S.q){var b=c.getAttribute('data-busca')||'',t=S.q.split(' ');for(var i=0;i<t.length;i++){if(b.indexOf(t[i])<0)return false;}}
  return true;}
function esc(t){return String(t).replace(/\\/g,'\\\\').replace(/"/g,'\\"');}
function aplicar(rolar){
  var r=[],sel='#faca-evite .caso';
  if(S.rot)sel+='[data-rot="'+S.rot+'"]';if(S.pop)sel+='[data-pops~="'+S.pop+'"]';if(S.passo)sel+='[data-passos~="'+S.passo+'"]';
  for(var k in MULTI){if(S[k].length)sel+=':is('+S[k].map(function(v){return '['+MULTI[k]+'~="'+v+'"]';}).join(',')+')';}
  if(S.q)S.q.split(' ').forEach(function(t){sel+='[data-busca*="'+esc(t)+'"]';});
  if(sel!=='#faca-evite .caso')r.push('#faca-evite .caso{display:none}',sel+'{display:flex}');
  var ativo='background:#24282C;color:#FFFFFF';
  ['rot','pop','passo'].forEach(function(k){r.push('#faca-evite [data-fv="'+k+':'+S[k]+'"]{'+ativo+'}','#faca-evite [data-fv="'+k+':'+S[k]+'"] .fx-n{color:rgba(255,255,255,.72)}');
    if(S[k])r.push('#faca-evite .fx-on[data-fv="'+k+':'+S[k]+'"]{display:inline-flex}');});
  r.push('#faca-evite .fx-pop[data-fv="pop:'+S.pop+'"] .cod{color:#E8A87C}','#faca-evite .fx-pop[data-fv="pop:'+S.pop+'"] .nome{color:#FFFFFF}',
         '#faca-evite .fx-passo[data-fv="passo:'+S.passo+'"] .num{color:#E8A87C}');
  for(var m in MULTI){S[m].forEach(function(v){r.push('#faca-evite .fx-chk[data-fv="'+m+':'+v+'"] .cb{background:#24282C;color:#FFFFFF}',
    '#faca-evite .fx-chk[data-fv="'+m+':'+v+'"]{background:#ECE8E1}','#faca-evite .fx-on[data-fv="'+m+':'+v+'"]{display:inline-flex}');});}
  if(S.pop)r.push('#faca-evite .fx-passos[data-pop="'+S.pop+'"]{display:flex}');
  if(S.q)r.push('#faca-evite #fx-q-on{display:inline-flex}','#fx-q-on .t::after{content:"Busca: \\201C'+esc(S.q)+'\\201D"}');
  var nm=S.dim.length+S.ferr.length;r.push('#fx-mais-n::after{content:"'+(nm?' · '+nm+' selecionado'+(nm>1?'s':''):'')+'"}');
  var cs=[].slice.call(document.querySelectorAll('#faca-evite .caso')),n=0,prim=null;
  cs.forEach(function(c){if(casa(c,'')){n++;if(!prim)prim=c;}});
  r.push('#fe-n::after{content:"'+n+' de '+cs.length+' casos"}');
  if(!n)r.push('#faca-evite #fe-vazio{display:block}');
  [].forEach.call(document.querySelectorAll('#faca-evite [data-n]'),function(el){
    var p=el.getAttribute('data-n').split(':'),k=p[0],v=p.slice(1).join(':'),q=0;
    cs.forEach(function(c){if(!casa(c,k))return;
      if(!v){q++;return;}
      if(k==='rot'){if(c.getAttribute('data-rot')===v)q++;}
      else if(k==='pop'){if(tem(c,'data-pops',v))q++;}
      else if(k==='passo'){if(tem(c,'data-pops',v.slice(0,6))&&tem(c,'data-passos',v))q++;}
      else if(tem(c,MULTI[k],v))q++;});
    r.push('#faca-evite [data-n="'+k+':'+v+'"]::after{content:"'+q+(el.classList.contains('lg')?(q===1?' caso':' casos'):'')+'"}');
    if(!q&&v)r.push('#faca-evite [data-fv="'+k+':'+v+'"]{opacity:.45}');});
  var e=document.getElementById('fe-estado');if(e)e.textContent=r.join('\n');
  if(rolar&&prim){var b=prim.getBoundingClientRect();if(b.top>innerHeight-80){var h=document.querySelector('header');var t=h?h.getBoundingClientRect().bottom:0;
    scrollTo({top:scrollY+b.top-t-24,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});}}
}
document.addEventListener('click',function(e){
  var t=e.target;if(!t||!t.closest)return;
  var b=t.closest('#faca-evite [data-fv]');
  if(b){e.preventDefault();var p=b.getAttribute('data-fv').split(':'),k=p[0],v=p.slice(1).join(':');
    if(k==='limpar'){S=VAZIO();var qi=document.getElementById('fe-q');if(qi)qi.value='';}
    else if(k==='mais'){document.documentElement.classList.toggle('fe-mais-on');return;}
    else if(k==='q'){S.q='';var qi2=document.getElementById('fe-q');if(qi2)qi2.value='';}
    else if(MULTI[k]){var i=S[k].indexOf(v);if(i>=0)S[k].splice(i,1);else if(v)S[k].push(v);else S[k]=[];}
    else{S[k]=(S[k]===v?'':v);if(k==='pop')S.passo='';}
    aplicar(!b.classList.contains('fx-on'));return;}
  var a=t.closest('a[href*="#caso-"]');
  if(a){var id=a.getAttribute('href').split('#')[1];var c=document.getElementById(id);if(c&&c.closest('#faca-evite')&&!casa(c,'')){S=VAZIO();var qi3=document.getElementById('fe-q');if(qi3)qi3.value='';aplicar(false);}}
},true);
var tq;
document.addEventListener('input',function(e){if(e.target&&e.target.id==='fe-q'){clearTimeout(tq);var v=e.target.value;tq=setTimeout(function(){S.q=nz(v);aplicar(false);},120);}},true);
document.addEventListener('keydown',function(e){if(e.target&&e.target.id==='fe-q'&&e.key==='Enter'){e.preventDefault();S.q=nz(e.target.value);aplicar(true);}},true);
function iniciar(){if(document.getElementById('faca-evite')){aplicar(false);}else setTimeout(iniciar,150);}
iniciar();
})();
</script>
"""

def numerar_fontes(casos):
    num, ordem = {}, []
    for c in casos:
        for f in c['fontes']:
            if f['url'] not in num:
                num[f['url']] = len(num) + 1; ordem.append((f, c['id']))
    return num, ordem

def secao(dados):
    casos = [c for c in dados['casos'] if c['local'] == 'procedimentos']
    num, ordem = numerar_fontes(casos)
    porid = {c['id']: c for c in dados['casos']}
    def linka(txt):
        return re.sub(r'C\d\d', lambda m: f'<a class="cid" href="#caso-{m.group(0).lower()}">{m.group(0)}</a>' if m.group(0) in porid and porid[m.group(0)]['local'] == 'procedimentos' else m.group(0), E(txt))
    sint = []
    for pop, d in dados['sintese_por_pop'].items():
        pid, nome, _ = POPS[pop]
        blocos = ''.join(f'<p><b>{k}</b></p><ul>' + ''.join(f'<li>{linka(x)}</li>' for x in v) + '</ul>' for k, v in d.items())
        sint.append(f'<div><h4><a href="#{pid}">{pop} · {E(nome)}</a></h4>{blocos}</div>')
    ferrs = sorted({f for c in casos for f in c['ferramentas']}, key=str.lower)
    slug = lambda f: re.sub(r'[^a-z0-9]+', '-', f.lower()).strip('-')
    cor = {'evite': '#A9541F', 'evite-faca': '#7A5A3A', 'faca': '#3B4045'}
    tabs = ''.join(f'<button type="button" class="fx-tab" data-fv="rot:{v}">' + (f'<span class="dot" style="background: {cor[v]}"></span>' if v else '')
                   + f'{E(r)} <span class="fx-n" data-n="rot:{v}"></span></button>'
                   for v, r in [('', 'Todos'), ('evite', 'Evite'), ('evite-faca', 'Evite → Faça'), ('faca', 'Faça')])
    pops = (f'<button type="button" class="fx-pop" data-fv="pop:"><span class="cod">TODOS</span><span class="nome">Todos os POPs</span><span class="fx-n lg" data-n="pop:"></span></button>'
            + ''.join(f'<button type="button" class="fx-pop" data-fv="pop:{p}"><span class="cod">{p}</span><span class="nome">{E(POPS[p][1])}</span><span class="fx-n lg" data-n="pop:{p}"></span></button>' for p in POPS))
    passos = ''.join(f'<div class="fx-passos" data-pop="{pop}" role="group" aria-label="Passos do {pop}">'
                     + ''.join(f'<button type="button" class="fx-passo" data-fv="passo:{pop}-{i}"><span class="num">{i}</span>{E(n)} <span class="fx-n" data-n="passo:{pop}-{i}"></span></button>'
                               for i, n in enumerate(POPS[pop][2], 1)) + '</div>' for pop in POPS)
    chk = lambda k, itens: ''.join(f'<button type="button" class="fx-chk" data-fv="{k}:{v}"><span class="cb">✓</span>{E(r)} <span class="fx-n" data-n="{k}:{v}"></span></button>' for v, r in itens)
    dims_it = [(f'd{d}', f'{d} {n}') for d, (_, n) in DIMS.items() if any(d in c['dimensoes'] for c in casos)]
    ferr_it = [(slug(f), f) for f in ferrs]
    on = lambda k, itens: ''.join(f'<button type="button" class="fx-on" data-fv="{k}:{v}" aria-label="Remover filtro {E(r)}">{E(r)} <span class="x">×</span></button>' for v, r in itens)
    filtros = ('<div class="fe-filtros" role="search" aria-label="Filtros dos casos">'
               '<div class="fx-topo"><div><label class="fx-lab" for="fe-q">BUSCAR NOS CASOS</label>'
               '<input id="fe-q" class="fx-busca" type="search" autocomplete="off" placeholder="Empresa, ferramenta ou termo: Cloudflare, segredo, canário..."></div>'
               '<div><span class="fx-lab">RÓTULO</span><div class="fx-tabs" role="group" aria-label="Rótulo">' + tabs + '</div></div></div>'
               '<div><span class="fx-lab">PROCEDIMENTO · ESCOLHA UM POP PARA VER OS PASSOS</span><div class="fx-pops" role="group" aria-label="POP">' + pops + '</div></div>'
               + passos +
               '<button type="button" class="fx-abrir" data-fv="mais:"><span>Dimensões da escala e ferramentas</span><span id="fx-mais-n"></span><span class="seta">▾</span></button>'
               '<div class="fx-mais"><div><span class="fx-lab">DIMENSÕES DA ESCALA · SELEÇÃO MÚLTIPLA</span><div class="fx-chks">' + chk('dim', dims_it) + '</div></div>'
               '<div><span class="fx-lab">FERRAMENTAS · SELEÇÃO MÚLTIPLA</span><div class="fx-chks">' + chk('ferr', ferr_it) + '</div></div></div>'
               '<div class="fx-resumo" aria-live="polite"><span id="fe-n"></span>'
               + on('rot', [('evite', 'Evite'), ('evite-faca', 'Evite → Faça'), ('faca', 'Faça')])
               + on('pop', [(p, f'{p} {POPS[p][1]}') for p in POPS])
               + on('passo', [(f'{p}-{i}', f'{p} · passo {i}') for p in POPS for i in range(1, len(POPS[p][2]) + 1)])
               + on('dim', dims_it) + on('ferr', ferr_it)
               + '<button type="button" class="fx-on" id="fx-q-on" data-fv="q:" aria-label="Remover busca"><span class="t"></span> <span class="x">×</span></button>'
               '<button type="button" class="fe-txt" data-fv="limpar:">Limpar filtros</button></div></div>')
    cards = '<div class="fe-grid">' + ''.join(card(c, num) for c in casos) + '</div>'
    fontes = '<ol class="fe-fontes">' + ''.join(f'<li id="fe-f-{num[f["url"]]}">{E(f["rotulo"])}. <a href="{E(f["url"])}" target="_blank" rel="noopener">{E(f["url"])}</a> <a href="#caso-{cid.lower()}" aria-label="Voltar ao caso {cid}">↩</a></li>' for f, cid in ordem) + '</ol>'
    n = {k: sum(1 for c in casos if c['rotulo'] == k) for k in ROT}
    return ('<section id="faca-evite" style="background: #F6F4F0"><div style="max-width: 1240px; margin: 0 auto; padding: 80px 24px">'
            '<div style="display: flex; flex-direction: column; gap: 14px; max-width: 860px">'
            '<span style="font-size: 13px; font-weight: 600; letter-spacing: .1em; color: #A9541F">CASOS REAIS VERIFICADOS</span>'
            '<h2 style="margin: 0; font-size: clamp(28px, 3.4vw, 40px); line-height: 1.1">Faça e Evite</h2>'
            f'<p style="margin: 0; font-size: 16.5px; line-height: 1.7; color: #3B4045">{len(casos)} casos públicos, com fonte conferida, ligados aos passos dos POPs que tratam de cada risco: '
            f'{n["evite"]} para evitar, {n["evite-faca"]} em que a própria organização publicou a correção e {n["faca"]} práticas documentadas por quem as executa. '
            'Os textos são paráfrases das fontes, escritos sem atribuir culpa a pessoas, no padrão de post-mortem sem culpa. Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.</p>'
            f'<p style="margin: 0; font-size: 15px; line-height: 1.6; color: #3B4045"><b>{E(NEUTRO)}</b></p>'
            '</div>'
            '<div class="fe-legenda">'
            '<p><span class="fe-chip" style="background: #F2E8DC; color: #8A4416">Evite</span> Prática, ausência de controle ou mau uso de ferramenta que gerou dano ou risco documentado.</p>'
            '<p><span class="fe-chip" style="background: #E9E4DC; color: #24282C">Evite → Faça</span> Incidente cuja correção foi publicada pela própria organização e conferida na fonte.</p>'
            '<p><span class="fe-chip" style="background: #3B4045; color: #FFFFFF">Faça</span> Prática documentada por quem a executa ou por pesquisa, que reduziu risco ou gerou evidência.</p>'
            '<p><b>Grau da fonte.</b> A: fonte primária oficial ou artigo revisado por pares. B: pesquisa técnica de terceiro reconhecido ou imprensa que reproduz comunicado oficial. C: relato de usuário, sem confirmação do fornecedor.</p>'
            '</div>'
            '<h3 style="margin: 40px 0 0; font-size: 22px">Síntese por POP</h3><div class="fe-sint">' + ''.join(sint) + '</div>'
            '<h3 style="margin: 40px 0 0; font-size: 22px">Os casos</h3>' + filtros + cards +
            '<div id="fe-vazio"><p style="margin: 0; font-size: 15px; color: #3B4045">Nenhum caso com esta combinação de filtros. Use "Limpar filtros" para ver todos.</p></div>'
            '<h3 style="margin: 40px 0 0; font-size: 22px">Fontes dos casos</h3>'
            '<p style="margin: 8px 0 0; font-size: 14px; color: #686C6F">Conferidas em 1º de dezembro de 2026. O link ↩ volta ao caso que cita a fonte. Dados dos casos em <a href="procedimentos/casos.json" style="color: #A9541F">casos.json</a>.</p>'
            + fontes + '</div></section>\n\n')

def relacionados(dados, pop):
    pri = {'evite-faca': 0, 'evite': 1, 'faca': 2}
    cs = [c for c in dados['casos'] if c['local'] == 'procedimentos' and any(p['pop'] == pop for p in c['pops'])]
    cs.sort(key=lambda c: (0 if c['pops'][0]['pop'] == pop else 1, pri[c['rotulo']], c['id']))
    itens = ''.join(f'<li>{chip(c)}<a href="#caso-{c["id"].lower()}">{E(cab_titulo(c))}</a></li>' for c in cs[:4])
    return (f'<div class="fe-rel" data-ferel="{pop}"><span>CASOS RELACIONADOS</span><ul>{itens}</ul>'
            f'<a href="#faca-evite" style="font-size: 13.5px; font-weight: 600; color: #A9541F">Ver os {len(cs)} casos deste POP em Faça e Evite</a></div>')

def entrada_busca(c, pagina):
    txt = ' '.join([c['resumo']['pt'], c['licao']['pt']]).strip()
    return [pagina, f'caso-{c["id"].lower()}', 'Caso', cab_titulo(c), txt[:400]]

def atualizar_busca(s, dados):
    m = re.search(r'const VDSE_IDX = /\*IDX\*/', s)
    arr, fim = json.JSONDecoder().raw_decode(s[m.end():])
    arr = [x for x in arr if x[2] != 'Caso']
    arr += [entrada_busca(c, 3) for c in dados['casos'] if c['local'] == 'procedimentos']
    arr += [entrada_busca(c, 0) for sec in FRAMEWORK.values() for c in dados['casos'] if c['id'] in sec and c['local'] != 'procedimentos']
    novo = json.dumps(arr, ensure_ascii=False, separators=(',', ':'))
    return s[:m.end()] + novo + s[m.end() + fim:]

def tirar(s, padrao):
    return re.sub(padrao, '', s, flags=re.S)

def pagina_proc(dados):
    p = os.path.join(SITE, 'procedimentos.html'); s = open(p, encoding='utf-8', newline='').read()
    s = tirar(s, r'<style id="vdse-fe-css">.*?</style>\n<style id="fe-estado"></style>\n')
    s = tirar(s, r'<script id="vdse-fe-js">.*?</script>\n')
    s = tirar(s, r'<section id="faca-evite".*?</section>\n\n')
    s = tirar(s, r'<div class="fe-rel" data-ferel="[^"]+">.*?</ul><a [^>]*>[^<]*</a></div>')
    s = s.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
    i = s.find('<section id="glossario"'); assert i > 0
    s = s[:i] + secao(dados) + s[i:]
    for pop, (pid, _, _) in POPS.items():
        a = s.find(f'<article id="{pid}"'); b = s.find('</article>', a); assert a > 0 and b > 0
        s = s[:b] + relacionados(dados, pop) + s[b:]
    if '["faca-evite", "Faça e Evite"]' not in s:
        s = s.replace('["matriz", "Matriz"]];', '["matriz", "Matriz"], ["faca-evite", "Faça e Evite"]];', 1)
        s = s.replace('const ids = ["aviso", "como", "pops", "modelos", "matriz", "glossario", "fontes"]',
                      'const ids = ["aviso", "como", "pops", "modelos", "matriz", "faca-evite", "glossario", "fontes"]', 1)
    assert '["faca-evite", "Faça e Evite"]' in s and '"matriz", "faca-evite", "glossario"' in s
    s = atualizar_busca(s, dados)
    open(p, 'w', encoding='utf-8', newline='').write(s)

def pagina_mat(dados):
    p = os.path.join(SITE, 'maturidade.html'); s = open(p, encoding='utf-8', newline='').read()
    porid = {c['id']: c for c in dados['casos']}
    def alvo(c):
        if c['local'] == 'procedimentos':
            return f'procedimentos.html#caso-{c["id"].lower()}'
        if any(c['id'] in v for v in FRAMEWORK.values()):
            return f'index.html#caso-{c["id"].lower()}'
        return c['fontes'][0]['url']
    fe = {k: [[ROT[porid[i]['rotulo']], cab_titulo(porid[i]), alvo(porid[i])] for i in v] for k, v in PORQUE.items()}
    linha = '    const FECASOS = ' + json.dumps(fe, ensure_ascii=False) + ';  // Faça e Evite: "Por que importa" por dimensão\n'
    s = re.sub(r'    const FECASOS = .*?;  // Faça e Evite: "Por que importa" por dimensão\n', '', s)
    INJ = 'hasCasos: !!FECASOS[x[0]], casos: (FECASOS[x[0]] || []).map((q) => ({ rot: q[0], label: q[1], href: q[2], ext: /^https?:/.test(q[2]) ? "_blank" : "_self" })), '
    s = s.replace(INJ, '')
    alvo_l = '    v.dimCards = d.D.map((x, i) => ({ hasPop: !!POPL[x[0]],'
    assert s.count(alvo_l) == 1, 'dimCards não encontrado'
    s = s.replace(alvo_l, linha + alvo_l.replace('({ hasPop', '({ ' + INJ + 'hasPop'), 1)
    tpl = ('<sc-if value="{{d.hasCasos}}" hint-placeholder-val="{{ false }}"><div data-feporque style="display: flex; flex-direction: column; gap: 5px; margin-top: 4px">'
           '<span style="font-size: 11px; font-weight: 600; letter-spacing: .06em; color: #686C6F">POR QUE IMPORTA · CASOS REAIS</span>'
           '<sc-for list="{{d.casos}}" as="cc" hint-placeholder-count="2"><a href="{{cc.href}}" target="{{cc.ext}}" style="font-size: 13px; line-height: 1.45; color: #24282C">'
           '<b style="color: #A9541F">{{cc.rot}}</b> · {{cc.label}}</a></sc-for></div></sc-if>')
    s = tirar(s, r'<sc-if value="\{\{d\.hasCasos\}\}".*?</sc-for></div></sc-if>')
    ancora = '<sc-if value="{{d.hasPop}}" hint-placeholder-val="{{ false }}">'
    assert s.count(ancora) == 1
    s = s.replace(ancora, tpl + ancora, 1)
    s = atualizar_busca(s, dados)
    open(p, 'w', encoding='utf-8', newline='').write(s)

def pagina_index(dados):
    p = os.path.join(SITE, 'index.html'); s = open(p, encoding='utf-8', newline='').read()
    porid = {c['id']: c for c in dados['casos']}
    s = tirar(s, r'<div class="fe-fw" data-fefw="[^"]+">.*?</div></div>\n')
    s = tirar(s, r'<style id="vdse-fe-css">.*?</style>\n<style id="fe-estado"></style>\n')
    s = s.replace('</head>', CSS + '</head>', 1)
    for sec, ids in FRAMEWORK.items():
        a = s.find(f'<section id="{sec}"'); b = s.find('</section>', a); assert a > 0 and b > 0
        cards = []
        for i in ids:
            c = porid[i]
            if c['local'] == 'procedimentos':
                cards.append(f'<div class="fwc">{chip(c)}<h4>{E(cab_titulo(c))}</h4><p>{E(c["licao"]["pt"] or c["resumo"]["pt"])}</p>'
                             f'<p><a href="procedimentos.html#caso-{i.lower()}">Ver o caso em Faça e Evite, nos Procedimentos</a></p></div>')
            else:
                fs = ' · '.join(f'<a href="{E(f["url"])}" target="_blank" rel="noopener">{E(f["rotulo"])} ↗</a>' for f in c['fontes'])
                pend = f'<p style="font-size: 13px">Pendência de verificação: {E(c["pendencia"])}</p>' if c['pendencia'] else ''
                cards.append(f'<div class="fwc" id="caso-{i.lower()}">{chip(c)}<h4>{E(cab_titulo(c))}</h4><p>{E(c["resumo"]["pt"])}</p>'
                             + (f'<p><b>Lição.</b> {E(c["licao"]["pt"])}</p>' if c['licao']['pt'] else '')
                             + f'<p style="font-size: 13px">Fonte, grau {E(c["confianca"])}: {fs}. Conferida em 1º de dezembro de 2026.</p>{pend}</div>')
        bloco = f'<div class="fe-fw" data-fefw="{sec}"><span>CASOS REAIS</span><div>' + ''.join(cards) + '</div></div>\n'
        s = s[:b] + bloco + s[b:]
    s = atualizar_busca(s, dados)
    open(p, 'w', encoding='utf-8', newline='').write(s)

def pagina_playbook(dados):
    p = os.path.join(SITE, 'playbook.html'); s = open(p, encoding='utf-8', newline='').read()
    s = atualizar_busca(s, dados)
    open(p, 'w', encoding='utf-8', newline='').write(s)

if __name__ == '__main__':
    if '--md' in sys.argv:
        d = ler_md(sys.argv[sys.argv.index('--md') + 1])
        os.makedirs(os.path.dirname(JSONP), exist_ok=True)
        json.dump(d, open(JSONP, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
        print('casos.json:', len(d['casos']), 'casos;', sum(1 for c in d['casos'] if c['local'] == 'procedimentos'), 'nos Procedimentos')
    dados = json.load(open(JSONP, encoding='utf-8'))
    pagina_proc(dados); pagina_mat(dados); pagina_index(dados); pagina_playbook(dados)
    print('páginas atualizadas')
