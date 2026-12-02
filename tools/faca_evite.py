"""Seção "Faça e Evite" (casos reais verificados) nos Procedimentos, com reflexos na Maturidade e no Framework.

Passo 1, só quando o arquivo de pesquisa mudar:
  python tools/faca_evite.py --md "<caminho>/VDSE-casos-reais-faca-evite.md"
  Lê o catálogo (seções 5, 6.3, 7, 10 e 11 do arquivo) e grava site/procedimentos/casos.json.
Casos de pesquisa posterior (lacunas): python tools/faca_evite.py --lacunas tools/casos/lacunas-dez26.json
Passo 2, sempre (idempotente):
  python tools/faca_evite.py
  A partir do casos.json, injeta em português, inglês e espanhol (nomes dos POPs em tools/pops/nomes_i18n.json):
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
# "Por que importa" na Maturidade: 1 a 3 casos por dimensão, a partir da matriz 6.2 do arquivo,
# com os casos das lacunas de dezembro de 2026 onde a dimensão era fraca (C45 em diante)
PORQUE = {'produto': ['C11', 'C36', 'C48'], 'arquitetura': ['C07', 'C37', 'C51'], 'design': ['C38', 'C57', 'C58'], 'qualidade': ['C02', 'C03', 'C41'],
          'seguranca': ['C15', 'C17', 'C20'], 'privacidade': ['C14', 'C54', 'C56'], 'ambientes': ['C12', 'C13', 'C27'],
          'entrega': ['C01', 'C02', 'C39'], 'observabilidade': ['C06', 'C09', 'C42'], 'dados': ['C33', 'C35', 'C45'],
          'ia': ['C27', 'C30', 'C34'], 'governanca': ['C10', 'C19', 'C50']}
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
  var FE=document.getElementById('faca-evite'),L=(FE&&FE.dataset)||{};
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
  if(S.q)r.push('#faca-evite #fx-q-on{display:inline-flex}','#fx-q-on .t::after{content:"'+esc(L.busca||'Busca')+': \\201C'+esc(S.q)+'\\201D"}');
  var nm=S.dim.length+S.ferr.length;r.push('#fx-mais-n::after{content:"'+(nm?' · '+nm+' '+(nm>1?(L.sels||'selecionados'):(L.sel||'selecionado')):'')+'"}');
  var cs=[].slice.call(document.querySelectorAll('#faca-evite .caso')),n=0,prim=null;
  cs.forEach(function(c){if(casa(c,'')){n++;if(!prim)prim=c;}});
  r.push('#fe-n::after{content:"'+n+' '+(L.de||'de')+' '+cs.length+' '+(L.casos||'casos')+'"}');
  if(!n)r.push('#faca-evite #fe-vazio{display:block}');
  [].forEach.call(document.querySelectorAll('#faca-evite [data-n]'),function(el){
    var p=el.getAttribute('data-n').split(':'),k=p[0],v=p.slice(1).join(':'),q=0;
    cs.forEach(function(c){if(!casa(c,k))return;
      if(!v){q++;return;}
      if(k==='rot'){if(c.getAttribute('data-rot')===v)q++;}
      else if(k==='pop'){if(tem(c,'data-pops',v))q++;}
      else if(k==='passo'){if(tem(c,'data-pops',v.slice(0,6))&&tem(c,'data-passos',v))q++;}
      else if(tem(c,MULTI[k],v))q++;});
    r.push('#faca-evite [data-n="'+k+':'+v+'"]::after{content:"'+q+(el.classList.contains('lg')?' '+(q===1?(L.caso||'caso'):(L.casos||'casos')):'')+'"}');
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

LANGS = {'': 'pt', 'en/': 'en', 'es/': 'es'}

# códigos e nomes dos POPs e passos por idioma (EN usa SOP; nomes de EN e ES vêm da página traduzida, ver carregar_nomes)
POPS_PT = POPS
POP_COD = {'pt': lambda p: p, 'es': lambda p: p, 'en': lambda p: p.replace('POP', 'SOP')}
DIMS_I18N = {
    'pt': {k: v[1] for k, v in DIMS.items()},
    'en': {'01': 'Product and requirements', '02': 'Architecture', '03': 'Design and design system', '04': 'Quality and testing',
           '05': 'Security', '06': 'Privacy', '07': 'Environments', '08': 'Delivery and release', '09': 'Observability',
           '10': 'Data and evidence', '11': 'AI and agents', '12': 'Governance and cost'},
    'es': {'01': 'Producto y requisitos', '02': 'Arquitectura', '03': 'Diseño y design system', '04': 'Calidad y pruebas',
           '05': 'Seguridad', '06': 'Privacidad', '07': 'Ambientes', '08': 'Entrega y release', '09': 'Observabilidad',
           '10': 'Datos y evidencias', '11': 'IA y agentes', '12': 'Gobernanza y costo'},
}
U = {
 'pt': dict(rot={'evite': 'Evite', 'faca': 'Faça', 'evite-faca': 'Evite → Faça'}, evid='evidência', grau='fonte grau', aconteceu='O que aconteceu', descreve='O que descreve',
            licao='Lição', onde='Onde o VDSE trata deste risco', passo='passo', passos='passos', dims='Dimensões da escala', tambem='Também', fonte='Fonte',
            conferida='Conferida em 1º de dezembro de 2026', pend='Pendência de verificação', ressalva='Ressalva', todos='Todos', todos_pops='Todos os POPs', todas='Todas',
            buscar='BUSCAR NOS CASOS', ph='Empresa, ferramenta ou termo: Cloudflare, segredo, canário...', rotulo='RÓTULO',
            proc='PROCEDIMENTO · ESCOLHA UM POP PARA VER OS PASSOS', passos_de='Passos do', mais='Dimensões da escala e ferramentas',
            dims_m='DIMENSÕES DA ESCALA · SELEÇÃO MÚLTIPLA', ferr_m='FERRAMENTAS · SELEÇÃO MÚLTIPLA', remover='Remover filtro', remover_q='Remover busca',
            limpar='Limpar filtros', filtros='Filtros dos casos', de='de', casos='casos', caso='caso', busca='Busca', sel='selecionado', sels='selecionados',
            eyebrow='CASOS REAIS VERIFICADOS', titulo='Faça e Evite',
            intro='{n} casos públicos, com fonte conferida, ligados aos passos dos POPs e às dimensões da escala: {e} para evitar, {ef} em que a própria organização publicou a correção e {f} práticas documentadas por quem as executa. Os textos são paráfrases das fontes, escritos sem atribuir culpa a pessoas, no padrão de post-mortem sem culpa. Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.',
            neutro=NEUTRO,
            leg_e='Prática, ausência de controle ou mau uso de ferramenta que gerou dano ou risco documentado.',
            leg_ef='Incidente cuja correção foi publicada pela própria organização e conferida na fonte.',
            leg_f='Prática documentada por quem a executa ou por pesquisa, que reduziu risco ou gerou evidência.',
            leg_g='<b>Grau da fonte.</b> A: fonte primária oficial ou artigo revisado por pares. B: pesquisa técnica de terceiro reconhecido ou imprensa que reproduz comunicado oficial. C: relato de usuário, sem confirmação do fornecedor.',
            sintese='Síntese por POP', os_casos='Os casos', vazio='Nenhum caso com esta combinação de filtros. Use "Limpar filtros" para ver todos.',
            fontes_t='Fontes dos casos', fontes_p='Conferidas em 1º de dezembro de 2026. O link ↩ volta ao caso que cita a fonte. Dados dos casos em',
            voltar='Voltar ao caso', relacionados='CASOS RELACIONADOS', ver_todos='Ver os {n} casos deste POP em Faça e Evite',
            porque='POR QUE IMPORTA · CASOS REAIS', fw='CASOS REAIS', fw_ver='Ver o caso em Faça e Evite, nos Procedimentos', fw_fonte='Fonte, grau',
            sint_rot={'Faça': 'Faça', 'Evite': 'Evite', 'Lacuna': 'Lacuna'}, idx_kind='Caso', menu='Faça e Evite'),
 'en': dict(rot={'evite': "Don't", 'faca': 'Do', 'evite-faca': "Don't → Do"}, evid='evidence', grau='source grade', aconteceu='What happened', descreve='What it describes',
            licao='Lesson', onde='Where VDSE addresses this risk', passo='step', passos='steps', dims='Scale dimensions', tambem='Also', fonte='Source',
            conferida='Checked on December 1, 2026', pend='Pending verification', ressalva='Caveat', todos='All', todos_pops='All SOPs', todas='All',
            buscar='SEARCH THE CASES', ph='Company, tool or term: Cloudflare, secret, canary...', rotulo='LABEL',
            proc='PROCEDURE · CHOOSE A SOP TO SEE ITS STEPS', passos_de='Steps of', mais='Scale dimensions and tools',
            dims_m='SCALE DIMENSIONS · MULTIPLE SELECTION', ferr_m='TOOLS · MULTIPLE SELECTION', remover='Remove filter', remover_q='Remove search',
            limpar='Clear filters', filtros='Case filters', de='of', casos='cases', caso='case', busca='Search', sel='selected', sels='selected',
            eyebrow='VERIFIED REAL CASES', titulo="Dos & Don'ts",
            intro="{n} public cases, with checked sources, linked to the SOP steps and to the scale dimensions: {e} to avoid, {ef} in which the organization itself published the fix and {f} practices documented by those who carry them out. The texts paraphrase the sources and are written without blaming individuals, following the blameless post-mortem standard. Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.",
            neutro='VDSE has no commercial partnership with vendors. Tools are mentioned for what they do or for what failed.',
            leg_e='A practice, missing control or misuse of a tool that caused documented harm or risk.',
            leg_ef='An incident whose fix was published by the organization itself and checked in the source.',
            leg_f='A practice documented by those who carry it out, or by research, that reduced risk or produced evidence.',
            leg_g='<b>Source grade.</b> A: official primary source or peer-reviewed article. B: technical research by a recognized third party, or press reproducing an official statement. C: user report, not confirmed by the vendor.',
            sintese='Summary by SOP', os_casos='The cases', vazio='No case matches this combination of filters. Use "Clear filters" to see them all.',
            fontes_t='Case sources', fontes_p='Checked on December 1, 2026. The ↩ link goes back to the case that cites the source. Case data in',
            voltar='Back to case', relacionados='RELATED CASES', ver_todos="See the {n} cases for this SOP in Dos & Don'ts",
            porque='WHY IT MATTERS · REAL CASES', fw='REAL CASES', fw_ver="See the case in Dos & Don'ts, in the Procedures", fw_fonte='Source, grade',
            sint_rot={'Faça': 'Do', 'Evite': "Don't", 'Lacuna': 'Gap'}, idx_kind='Case', menu="Dos & Don'ts"),
 'es': dict(rot={'evite': 'Evita', 'faca': 'Haz', 'evite-faca': 'Evita → Haz'}, evid='evidencia', grau='fuente grado', aconteceu='Qué ocurrió', descreve='Qué describe',
            licao='Lección', onde='Dónde el VDSE aborda este riesgo', passo='paso', passos='pasos', dims='Dimensiones de la escala', tambem='También', fonte='Fuente',
            conferida='Verificada el 1 de diciembre de 2026', pend='Verificación pendiente', ressalva='Salvedad', todos='Todos', todos_pops='Todos los POP', todas='Todas',
            buscar='BUSCAR EN LOS CASOS', ph='Empresa, herramienta o término: Cloudflare, secreto, canary...', rotulo='ETIQUETA',
            proc='PROCEDIMIENTO · ELIJA UN POP PARA VER LOS PASOS', passos_de='Pasos del', mais='Dimensiones de la escala y herramientas',
            dims_m='DIMENSIONES DE LA ESCALA · SELECCIÓN MÚLTIPLE', ferr_m='HERRAMIENTAS · SELECCIÓN MÚLTIPLE', remover='Quitar filtro', remover_q='Quitar búsqueda',
            limpar='Limpiar filtros', filtros='Filtros de los casos', de='de', casos='casos', caso='caso', busca='Búsqueda', sel='seleccionado', sels='seleccionados',
            eyebrow='CASOS REALES VERIFICADOS', titulo='Qué hacer y qué evitar',
            intro='{n} casos públicos, con fuente verificada, vinculados a los pasos de los POP y a las dimensiones de la escala: {e} para evitar, {ef} en los que la propia organización publicó la corrección y {f} prácticas documentadas por quienes las ejecutan. Los textos son paráfrasis de las fuentes, escritos sin atribuir culpa a personas, según el estándar de post-mortem sin culpa. Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.',
            neutro='El VDSE no tiene alianzas comerciales con proveedores. Las herramientas se citan por lo que hacen o por lo que falló.',
            leg_e='Práctica, ausencia de control o mal uso de una herramienta que causó daño o riesgo documentado.',
            leg_ef='Incidente cuya corrección fue publicada por la propia organización y verificada en la fuente.',
            leg_f='Práctica documentada por quienes la ejecutan o por investigación, que redujo el riesgo o generó evidencia.',
            leg_g='<b>Grado de la fuente.</b> A: fuente primaria oficial o artículo revisado por pares. B: investigación técnica de un tercero reconocido o prensa que reproduce un comunicado oficial. C: relato de usuario, sin confirmación del proveedor.',
            sintese='Síntesis por POP', os_casos='Los casos', vazio='Ningún caso con esta combinación de filtros. Use "Limpiar filtros" para ver todos.',
            fontes_t='Fuentes de los casos', fontes_p='Verificadas el 1 de diciembre de 2026. El enlace ↩ vuelve al caso que cita la fuente. Datos de los casos en',
            voltar='Volver al caso', relacionados='CASOS RELACIONADOS', ver_todos='Ver los {n} casos de este POP en Qué hacer y qué evitar',
            porque='POR QUÉ IMPORTA · CASOS REALES', fw='CASOS REALES', fw_ver='Ver el caso en Qué hacer y qué evitar, en los Procedimientos', fw_fonte='Fuente, grado',
            sint_rot={'Faça': 'Haz', 'Evite': 'Evita', 'Lacuna': 'Brecha'}, idx_kind='Caso', menu='Qué hacer y qué evitar'),
}
NOMES = {'pt': {p: (POPS[p][1], POPS[p][2]) for p in POPS}}  # en/es preenchidos por carregar_nomes()

def carregar_nomes():
    p = os.path.join(RAIZ, 'tools', 'pops', 'nomes_i18n.json')
    if os.path.exists(p):
        NOMES.update(json.load(open(p, encoding='utf-8')))

def T(c, campo, lg):
    """Texto de um caso no idioma: pt nos campos do topo; en/es em c['i18n'][lg], com o pt como reserva."""
    pt = {'titulo': c['titulo']['pt'], 'licao': c['licao']['pt'], 'resumo': c['resumo']['pt'], 'correcao': c['correcao']['pt']}.get(campo, c.get(campo))
    if lg == 'pt':
        return pt
    v = c.get('i18n', {}).get(lg, {}).get(campo)
    return v if v not in (None, '', []) else pt

def rot_fonte(c, i, lg):
    if lg != 'pt':
        r = c.get('i18n', {}).get(lg, {}).get('fontes_rotulos')
        if r and i < len(r) and r[i]:
            return r[i]
    return c['fontes'][i]['rotulo']

def chip(c, lg='pt'):
    cor = {'evite': 'background: #F2E8DC; color: #8A4416', 'faca': 'background: #3B4045; color: #FFFFFF', 'evite-faca': 'background: #E9E4DC; color: #24282C'}[c['rotulo']]
    ev = ' · ' + U[lg]['evid'] if c['evidencia'] else ''
    return f'<span class="fe-chip" style="{cor}">{E(U[lg]["rot"][c["rotulo"]])}{ev}</span>'

def nz(t):
    import unicodedata
    t = unicodedata.normalize('NFD', str(t).lower())
    return re.sub(r'\s+', ' ', ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn')).strip()

def card(c, num, lg):
    u = U[lg]
    pops = ' '.join(p['pop'] for p in c['pops'])
    passos = ' '.join(f'{p["pop"]}-{n}' for p in c['pops'] for n in p['passos'])
    dims = ' '.join('d' + d for d in c['dimensoes'])
    ferr = ' '.join(re.sub(r'[^a-z0-9]+', '-', f.lower()).strip('-') for f in c['ferramentas'])
    titulo = T(c, 'titulo', lg)
    busca = E(nz(' '.join([c['id'], titulo, T(c, 'resumo', lg), T(c, 'correcao', lg), T(c, 'licao', lg), ' '.join(c['ferramentas']),
                            ' '.join(rot_fonte(c, i, lg) for i in range(len(c['fontes'])))])))
    H = [f'<article class="caso" id="caso-{c["id"].lower()}" data-rot="{c["rotulo"]}" data-pops="{pops}" data-passos="{passos}" data-dims="{dims}" data-ferr="{ferr}" data-busca="{busca}">',
         f'<div class="fe-topo">{chip(c, lg)}<span class="fe-id">{c["id"]} · {u["grau"]} {E(c["confianca"])}</span></div>',
         f'<h4>{E(titulo)}</h4>']
    rot_res = u['descreve'] if c['rotulo'] == 'faca' else u['aconteceu']
    intro, itens = T(c, 'resumo_intro', lg), T(c, 'resumo_itens', lg)
    if itens:
        H.append(f'<p class="fe-rot">{rot_res}</p>')
        if intro:
            H.append(f'<p>{E(intro)}</p>')
        H.append('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in itens) + '</ul>')
    elif intro:
        H.append(f'<p><b>{rot_res}.</b> {E(intro)}</p>' if c['rotulo'] != 'faca' else f'<p>{E(intro)}</p>')
    ct = T(c, 'correcao_titulo', lg)
    if ct:
        H.append(f'<p class="fe-rot">{E(ct)}</p>')
        if T(c, 'correcao_intro', lg):
            H.append(f'<p>{E(T(c, "correcao_intro", lg))}</p>')
        if T(c, 'correcao_itens', lg):
            H.append('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in T(c, 'correcao_itens', lg)) + '</ul>')
    if T(c, 'licao', lg):
        H.append(f'<p class="fe-licao"><b>{u["licao"]}.</b> {E(T(c, "licao", lg))}</p>')
    if c['pops']:
        lig = []
        for p in c['pops']:
            pid = POPS[p['pop']][0]; nome, nps = NOMES[lg][p['pop']]
            ps = ', '.join(f'{n} · {nps[n - 1].lower() if n <= len(nps) else ""}'.rstrip(' ·') for n in p['passos'])
            lig.append(f'<a href="#{pid}">{POP_COD[lg](p["pop"])} {E(nome)}</a>' + (f' ({u["passos"] if len(p["passos"]) > 1 else u["passo"]} {E(ps)})' if p['passos'] else ''))
        H.append(f'<p class="fe-onde"><b>{u["onde"]}.</b> ' + '; '.join(lig) + '.</p>')
    extra = []
    if c['dimensoes']:
        extra.append(f'{u["dims"]}: ' + ', '.join(f'<a href="maturidade.html#md-{DIMS[d][0]}">{d} {E(DIMS_I18N[lg][d])}</a>' for d in c['dimensoes']))
    ol = T(c, 'outros_lugares', lg)
    if ol:
        extra.append(f'{u["tambem"]}: ' + E('; '.join(ol)))
    if extra:
        H.append('<p class="fe-meta">' + '. '.join(extra) + '.</p>')
    fs = ' · '.join(f'<a class="cite" href="#fe-f-{num[f["url"]]}">[{num[f["url"]]}]</a> <a href="{E(f["url"])}" target="_blank" rel="noopener">{E(rot_fonte(c, i, lg))} ↗</a>' for i, f in enumerate(c['fontes']))
    H.append(f'<p class="fe-fonte"><b>{u["fonte"]}.</b> {fs}. {u["conferida"]}.</p>')
    if T(c, 'pendencia', lg):
        H.append(f'<p class="fe-pend"><b>{u["pend"]}:</b> {E(T(c, "pendencia", lg))}</p>')
    if T(c, 'ressalva', lg):
        H.append(f'<p class="fe-pend"><b>{u["ressalva"]}:</b> {E(T(c, "ressalva", lg))}</p>')
    H.append('</article>')
    return ''.join(H)

def numerar_fontes(casos):
    num, ordem = {}, []
    for c in casos:
        for i, f in enumerate(c['fontes']):
            if f['url'] not in num:
                num[f['url']] = len(num) + 1; ordem.append((c, i))
    return num, ordem

def secao(dados, lg):
    u = U[lg]
    casos = [c for c in dados['casos'] if c['local'] == 'procedimentos']
    num, ordem = numerar_fontes(casos)
    porid = {c['id']: c for c in dados['casos']}
    def linka(txt):
        return re.sub(r'C\d\d', lambda m: f'<a class="cid" href="#caso-{m.group(0).lower()}">{m.group(0)}</a>' if m.group(0) in porid and porid[m.group(0)]['local'] == 'procedimentos' else m.group(0), E(txt))
    sintese = dados['sintese_por_pop'] if lg == 'pt' else dados.get('sintese_i18n', {}).get(lg, dados['sintese_por_pop'])
    sint = []
    for pop, d in sintese.items():
        pid = POPS[pop][0]; nome = NOMES[lg][pop][0]
        blocos = ''.join(f'<p><b>{E(u["sint_rot"].get(k, k))}</b></p><ul>' + ''.join(f'<li>{linka(x)}</li>' for x in v) + '</ul>' for k, v in d.items())
        sint.append(f'<div><h4><a href="#{pid}">{POP_COD[lg](pop)} · {E(nome)}</a></h4>{blocos}</div>')
    ferrs = sorted({f for c in casos for f in c['ferramentas']}, key=str.lower)
    slug = lambda f: re.sub(r'[^a-z0-9]+', '-', f.lower()).strip('-')
    cor = {'evite': '#A9541F', 'evite-faca': '#7A5A3A', 'faca': '#3B4045'}
    tabs = ''.join(f'<button type="button" class="fx-tab" data-fv="rot:{v}">' + (f'<span class="dot" style="background: {cor[v]}"></span>' if v else '')
                   + f'{E(r)} <span class="fx-n" data-n="rot:{v}"></span></button>'
                   for v, r in [('', u['todos'])] + [(k, u['rot'][k]) for k in ('evite', 'evite-faca', 'faca')])
    pops = (f'<button type="button" class="fx-pop" data-fv="pop:"><span class="cod">{E(u["todos"].upper())}</span><span class="nome">{E(u["todos_pops"])}</span><span class="fx-n lg" data-n="pop:"></span></button>'
            + ''.join(f'<button type="button" class="fx-pop" data-fv="pop:{p}"><span class="cod">{POP_COD[lg](p)}</span><span class="nome">{E(NOMES[lg][p][0])}</span><span class="fx-n lg" data-n="pop:{p}"></span></button>' for p in POPS))
    passos = ''.join(f'<div class="fx-passos" data-pop="{pop}" role="group" aria-label="{u["passos_de"]} {POP_COD[lg](pop)}">'
                     + ''.join(f'<button type="button" class="fx-passo" data-fv="passo:{pop}-{i}"><span class="num">{i}</span>{E(n)} <span class="fx-n" data-n="passo:{pop}-{i}"></span></button>'
                               for i, n in enumerate(NOMES[lg][pop][1], 1)) + '</div>' for pop in POPS)
    chk = lambda k, itens: ''.join(f'<button type="button" class="fx-chk" data-fv="{k}:{v}"><span class="cb">✓</span>{E(r)} <span class="fx-n" data-n="{k}:{v}"></span></button>' for v, r in itens)
    dims_it = [(f'd{d}', f'{d} {DIMS_I18N[lg][d]}') for d in DIMS if any(d in c['dimensoes'] for c in casos)]
    ferr_it = [(slug(f), f) for f in ferrs]
    on = lambda k, itens: ''.join(f'<button type="button" class="fx-on" data-fv="{k}:{v}" aria-label="{u["remover"]} {E(r)}">{E(r)} <span class="x">×</span></button>' for v, r in itens)
    filtros = (f'<div class="fe-filtros" role="search" aria-label="{u["filtros"]}">'
               f'<div class="fx-topo"><div><label class="fx-lab" for="fe-q">{u["buscar"]}</label>'
               f'<input id="fe-q" class="fx-busca" type="search" autocomplete="off" placeholder="{E(u["ph"])}"></div>'
               f'<div><span class="fx-lab">{u["rotulo"]}</span><div class="fx-tabs" role="group" aria-label="{u["rotulo"].capitalize()}">' + tabs + '</div></div></div>'
               f'<div><span class="fx-lab">{u["proc"]}</span><div class="fx-pops" role="group" aria-label="{POP_COD[lg]("POP")}">' + pops + '</div></div>'
               + passos +
               f'<button type="button" class="fx-abrir" data-fv="mais:"><span>{u["mais"]}</span><span id="fx-mais-n"></span><span class="seta">▾</span></button>'
               f'<div class="fx-mais"><div><span class="fx-lab">{u["dims_m"]}</span><div class="fx-chks">' + chk('dim', dims_it) + '</div></div>'
               f'<div><span class="fx-lab">{u["ferr_m"]}</span><div class="fx-chks">' + chk('ferr', ferr_it) + '</div></div></div>'
               '<div class="fx-resumo" aria-live="polite"><span id="fe-n"></span>'
               + on('rot', [(k, u['rot'][k]) for k in ('evite', 'evite-faca', 'faca')])
               + on('pop', [(p, f'{POP_COD[lg](p)} {NOMES[lg][p][0]}') for p in POPS])
               + on('passo', [(f'{p}-{i}', f'{POP_COD[lg](p)} · {u["passo"]} {i}') for p in POPS for i in range(1, len(NOMES[lg][p][1]) + 1)])
               + on('dim', dims_it) + on('ferr', ferr_it)
               + f'<button type="button" class="fx-on" id="fx-q-on" data-fv="q:" aria-label="{u["remover_q"]}"><span class="t"></span> <span class="x">×</span></button>'
               f'<button type="button" class="fe-txt" data-fv="limpar:">{u["limpar"]}</button></div></div>')
    cards = '<div class="fe-grid">' + ''.join(card(c, num, lg) for c in casos) + '</div>'
    fontes = '<ol class="fe-fontes">' + ''.join(
        f'<li id="fe-f-{num[c["fontes"][i]["url"]]}">{E(rot_fonte(c, i, lg))}. <a href="{E(c["fontes"][i]["url"])}" target="_blank" rel="noopener">{E(c["fontes"][i]["url"])}</a> '
        f'<a href="#caso-{c["id"].lower()}" aria-label="{u["voltar"]} {c["id"]}">↩</a></li>' for c, i in ordem) + '</ol>'
    n = {k: sum(1 for c in casos if c['rotulo'] == k) for k in ROT}
    json_rel = 'procedimentos/casos.json' if lg == 'pt' else '../procedimentos/casos.json'
    dados_l = f'data-de="{u["de"]}" data-casos="{u["casos"]}" data-caso="{u["caso"]}" data-busca="{u["busca"]}" data-sel="{u["sel"]}" data-sels="{u["sels"]}"'
    return (f'<section id="faca-evite" {dados_l} style="background: #F6F4F0"><div style="max-width: 1240px; margin: 0 auto; padding: 80px 24px">'
            '<div style="display: flex; flex-direction: column; gap: 14px; max-width: 860px">'
            f'<span style="font-size: 13px; font-weight: 600; letter-spacing: .1em; color: #A9541F">{u["eyebrow"]}</span>'
            f'<h2 style="margin: 0; font-size: clamp(28px, 3.4vw, 40px); line-height: 1.1">{E(u["titulo"])}</h2>'
            f'<p style="margin: 0; font-size: 16.5px; line-height: 1.7; color: #3B4045">{E(u["intro"].format(n=len(casos), e=n["evite"], ef=n["evite-faca"], f=n["faca"]))}</p>'
            f'<p style="margin: 0; font-size: 15px; line-height: 1.6; color: #3B4045"><b>{E(u["neutro"])}</b></p>'
            '</div><div class="fe-legenda">'
            f'<p><span class="fe-chip" style="background: #F2E8DC; color: #8A4416">{E(u["rot"]["evite"])}</span> {u["leg_e"]}</p>'
            f'<p><span class="fe-chip" style="background: #E9E4DC; color: #24282C">{E(u["rot"]["evite-faca"])}</span> {u["leg_ef"]}</p>'
            f'<p><span class="fe-chip" style="background: #3B4045; color: #FFFFFF">{E(u["rot"]["faca"])}</span> {u["leg_f"]}</p>'
            f'<p>{u["leg_g"]}</p></div>'
            f'<h3 style="margin: 40px 0 0; font-size: 22px">{u["sintese"]}</h3><div class="fe-sint">' + ''.join(sint) + '</div>'
            f'<h3 style="margin: 40px 0 0; font-size: 22px">{u["os_casos"]}</h3>' + filtros + cards +
            f'<div id="fe-vazio"><p style="margin: 0; font-size: 15px; color: #3B4045">{E(u["vazio"])}</p></div>'
            f'<h3 style="margin: 40px 0 0; font-size: 22px">{u["fontes_t"]}</h3>'
            f'<p style="margin: 8px 0 0; font-size: 14px; color: #686C6F">{u["fontes_p"]} <a href="{json_rel}" style="color: #A9541F">casos.json</a>.</p>'
            + fontes + '</div></section>\n\n')

def relacionados(dados, pop, lg):
    u = U[lg]
    pri = {'evite-faca': 0, 'evite': 1, 'faca': 2}
    cs = [c for c in dados['casos'] if c['local'] == 'procedimentos' and any(p['pop'] == pop for p in c['pops'])]
    cs.sort(key=lambda c: (0 if c['pops'][0]['pop'] == pop else 1, pri[c['rotulo']], c['id']))
    itens = ''.join(f'<li>{chip(c, lg)}<a href="#caso-{c["id"].lower()}">{E(T(c, "titulo", lg))}</a></li>' for c in cs[:4])
    return (f'<div class="fe-rel" data-ferel="{pop}"><span>{u["relacionados"]}</span><ul>{itens}</ul>'
            f'<a href="#faca-evite" style="font-size: 13.5px; font-weight: 600; color: #A9541F">{E(u["ver_todos"].format(n=len(cs)))}</a></div>')

def entrada_busca(c, pagina, lg):
    txt = ' '.join([T(c, 'resumo', lg) or '', T(c, 'licao', lg) or '']).strip()
    return [pagina, f'caso-{c["id"].lower()}', U[lg]['idx_kind'], T(c, 'titulo', lg), txt[:400]]

def atualizar_busca(s, dados, lg):
    m = re.search(r'const VDSE_IDX = /\*IDX\*/', s)
    arr, fim = json.JSONDecoder().raw_decode(s[m.end():])
    kinds = {U[k]['idx_kind'] for k in U}
    arr = [x for x in arr if not (x[2] in kinds and str(x[1]).startswith('caso-'))]
    arr += [entrada_busca(c, 3, lg) for c in dados['casos'] if c['local'] == 'procedimentos']
    arr += [entrada_busca(c, 0, lg) for sec in FRAMEWORK.values() for c in dados['casos'] if c['id'] in sec and c['local'] != 'procedimentos']
    novo = json.dumps(arr, ensure_ascii=False, separators=(',', ':'))
    return s[:m.end()] + novo + s[m.end() + fim:]

def tirar(s, padrao):
    return re.sub(padrao, '', s, flags=re.S)

def caminho(d, pg):
    return os.path.join(SITE, d, pg)

def pagina_proc(dados, d, lg):
    p = caminho(d, 'procedimentos.html')
    if not os.path.exists(p):
        return
    s = open(p, encoding='utf-8', newline='').read()
    s = tirar(s, r'<style id="vdse-fe-css">.*?</style>\n<style id="fe-estado"></style>\n')
    s = tirar(s, r'<script id="vdse-fe-js">.*?</script>\n')
    s = tirar(s, r'<section id="faca-evite".*?</section>\n\n')
    s = tirar(s, r'<div class="fe-rel" data-ferel="[^"]+">.*?</ul><a [^>]*>[^<]*</a></div>')
    s = s.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
    i = s.find('<section id="glossario"'); assert i > 0
    s = s[:i] + secao(dados, lg) + s[i:]
    for pop, (pid, _, _) in POPS.items():
        a = s.find(f'<article id="{pid}"'); b = s.find('</article>', a); assert a > 0 and b > 0
        s = s[:b] + relacionados(dados, pop, lg) + s[b:]
    s = re.sub(r', \["faca-evite", "[^"]*"\]\];', '];', s)
    s, k = re.subn(r'(\["matriz", "[^"]*"\])\];', lambda m: m.group(1) + f', ["faca-evite", "{U[lg]["menu"]}"]];', s, count=1)
    assert k == 1, 'nav da página dos Procedimentos não encontrado'
    if '"matriz", "faca-evite", "glossario"' not in s:
        s = s.replace('const ids = ["aviso", "como", "pops", "modelos", "matriz", "glossario", "fontes"]',
                      'const ids = ["aviso", "como", "pops", "modelos", "matriz", "faca-evite", "glossario", "fontes"]', 1)
    s = atualizar_busca(s, dados, lg)
    open(p, 'w', encoding='utf-8', newline='').write(s)

def pagina_mat(dados, d, lg):
    p = caminho(d, 'maturidade.html'); s = open(p, encoding='utf-8', newline='').read()
    porid = {c['id']: c for c in dados['casos']}
    def alvo(c):
        if c['local'] == 'procedimentos':
            return f'procedimentos.html#caso-{c["id"].lower()}'
        if any(c['id'] in v for v in FRAMEWORK.values()):
            return f'index.html#caso-{c["id"].lower()}'
        return c['fontes'][0]['url']
    fe = {k: [[U[lg]['rot'][porid[i]['rotulo']], T(porid[i], 'titulo', lg), alvo(porid[i])] for i in v if i in porid] for k, v in PORQUE.items()}
    linha = '    const FECASOS = ' + json.dumps(fe, ensure_ascii=False) + ';  // Faça e Evite: "Por que importa" por dimensão\n'
    s = re.sub(r'    const FECASOS = .*?;  // Faça e Evite: "Por que importa" por dimensão\n', '', s)
    INJ = 'hasCasos: !!FECASOS[x[0]], casos: (FECASOS[x[0]] || []).map((q) => ({ rot: q[0], label: q[1], href: q[2], ext: /^https?:/.test(q[2]) ? "_blank" : "_self" })), '
    s = s.replace(INJ, '')
    alvo_l = '    v.dimCards = d.D.map((x, i) => ({ hasPop: !!POPL[x[0]],'
    if s.count(alvo_l) != 1:
        print('  aviso:', d + 'maturidade.html', 'ainda sem os links dos POPs; rode tools/integrar_idiomas.py antes')
        return
    s = s.replace(alvo_l, linha + alvo_l.replace('({ hasPop', '({ ' + INJ + 'hasPop'), 1)
    tpl = ('<sc-if value="{{d.hasCasos}}" hint-placeholder-val="{{ false }}"><div data-feporque style="display: flex; flex-direction: column; gap: 5px; margin-top: 4px">'
           f'<span style="font-size: 11px; font-weight: 600; letter-spacing: .06em; color: #686C6F">{U[lg]["porque"]}</span>'
           '<sc-for list="{{d.casos}}" as="cc" hint-placeholder-count="2"><a href="{{cc.href}}" target="{{cc.ext}}" style="font-size: 13px; line-height: 1.45; color: #24282C">'
           '<b style="color: #A9541F">{{cc.rot}}</b> · {{cc.label}}</a></sc-for></div></sc-if>')
    s = tirar(s, r'<sc-if value="\{\{d\.hasCasos\}\}".*?</sc-for></div></sc-if>')
    ancora = '<sc-if value="{{d.hasPop}}" hint-placeholder-val="{{ false }}">'
    assert s.count(ancora) == 1
    s = s.replace(ancora, tpl + ancora, 1)
    s = atualizar_busca(s, dados, lg)
    open(p, 'w', encoding='utf-8', newline='').write(s)

def pagina_index(dados, d, lg):
    u = U[lg]
    p = caminho(d, 'index.html'); s = open(p, encoding='utf-8', newline='').read()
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
                cards.append(f'<div class="fwc">{chip(c, lg)}<h4>{E(T(c, "titulo", lg))}</h4><p>{E(T(c, "licao", lg) or T(c, "resumo", lg))}</p>'
                             f'<p><a href="procedimentos.html#caso-{i.lower()}">{E(u["fw_ver"])}</a></p></div>')
            else:
                fs = ' · '.join(f'<a href="{E(f["url"])}" target="_blank" rel="noopener">{E(rot_fonte(c, k, lg))} ↗</a>' for k, f in enumerate(c['fontes']))
                pend = f'<p style="font-size: 13px">{u["pend"]}: {E(T(c, "pendencia", lg))}</p>' if T(c, 'pendencia', lg) else ''
                cards.append(f'<div class="fwc" id="caso-{i.lower()}">{chip(c, lg)}<h4>{E(T(c, "titulo", lg))}</h4><p>{E(T(c, "resumo", lg))}</p>'
                             + (f'<p><b>{u["licao"]}.</b> {E(T(c, "licao", lg))}</p>' if T(c, 'licao', lg) else '')
                             + f'<p style="font-size: 13px">{u["fw_fonte"]} {E(c["confianca"])}: {fs}. {u["conferida"]}.</p>{pend}</div>')
        bloco = f'<div class="fe-fw" data-fefw="{sec}"><span>{u["fw"]}</span><div>' + ''.join(cards) + '</div></div>\n'
        s = s[:b] + bloco + s[b:]
    s = atualizar_busca(s, dados, lg)
    open(p, 'w', encoding='utf-8', newline='').write(s)

def pagina_playbook(dados, d, lg):
    p = caminho(d, 'playbook.html'); s = open(p, encoding='utf-8', newline='').read()
    s = atualizar_busca(s, dados, lg)
    open(p, 'w', encoding='utf-8', newline='').write(s)

# ---------------------------------------------------------------- casos novos (lacunas L1 a L8)
def incorporar_lacunas(dados, arquivos):
    """Acrescenta casos de pesquisa nova (lista no formato das lacunas) com ids a partir do último."""
    existentes = {(c['titulo']['pt']) for c in dados['casos']}
    prox = max(int(c['id'][1:]) for c in dados['casos']) + 1
    novos = 0
    for arq in arquivos:
        for x in json.load(open(arq, encoding='utf-8')):
            if x['titulo'] in existentes:
                continue
            cid = f'C{prox:02d}'; prox += 1; novos += 1
            dados['casos'].append({
                'id': cid, 'rotulo': x['rotulo'], 'evidencia': False, 'local': 'procedimentos', 'lacuna': x.get('lacuna', ''),
                'titulo': {'pt': x['titulo'], 'en': '', 'es': ''}, 'ano': x.get('ano'), 'confianca': x['confianca'],
                'resumo': {'pt': ' '.join([x.get('resumo_intro', '')] + x.get('resumo_itens', [])).strip(), 'en': '', 'es': ''},
                'resumo_itens': x.get('resumo_itens', []), 'resumo_intro': x.get('resumo_intro', ''),
                'correcao': {'pt': ' '.join([x.get('correcao_intro', '')] + x.get('correcao_itens', [])).strip(), 'en': '', 'es': ''},
                'correcao_titulo': x.get('correcao_titulo', ''), 'correcao_itens': x.get('correcao_itens', []), 'correcao_intro': x.get('correcao_intro', ''),
                'licao': {'pt': x.get('licao', ''), 'en': '', 'es': ''}, 'pops': x.get('pops', []), 'dimensoes': sorted(x.get('dimensoes', [])),
                'outros_lugares': x.get('outros_lugares', []), 'ferramentas': x.get('ferramentas', []),
                'fontes': [{'url': f['url'], 'rotulo': f['rotulo'], 'verificado_em': DATA_VERIF, 'papel': 'principal' if k == 0 else 'apoio'} for k, f in enumerate(x['fontes'])],
                'pendencia': x.get('pendencia', ''), 'ressalva': x.get('ressalva', ''),
            })
    return novos

if __name__ == '__main__':
    carregar_nomes()
    antigo = json.load(open(JSONP, encoding='utf-8')) if os.path.exists(JSONP) else None
    if '--md' in sys.argv:
        d = ler_md(sys.argv[sys.argv.index('--md') + 1])
        if antigo:  # preserva traduções, sínteses traduzidas e casos de pesquisa posterior ao arquivo
            velhos = {c['id']: c for c in antigo['casos']}
            for c in d['casos']:
                if 'i18n' in velhos.get(c['id'], {}):
                    c['i18n'] = velhos[c['id']]['i18n']
            ids = {c['id'] for c in d['casos']}
            d['casos'] += [c for c in antigo['casos'] if c['id'] not in ids]
            for k in ('sintese_i18n',):
                if k in antigo:
                    d[k] = antigo[k]
            if 'sintese_por_pop' in antigo:
                d['sintese_por_pop'] = antigo['sintese_por_pop']
        antigo = d
    if '--lacunas' in sys.argv:
        arqs = sys.argv[sys.argv.index('--lacunas') + 1:]
        print('casos novos:', incorporar_lacunas(antigo, arqs))
    if '--md' in sys.argv or '--lacunas' in sys.argv:
        json.dump(antigo, open(JSONP, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    dados = json.load(open(JSONP, encoding='utf-8'))
    print('casos.json:', len(dados['casos']), 'casos;', sum(1 for c in dados['casos'] if c['local'] == 'procedimentos'), 'na seção')
    for d, lg in LANGS.items():
        if lg != 'pt' and lg not in NOMES:
            print('  sem nomes traduzidos para', lg, '(tools/pops/nomes_i18n.json); pulando')
            continue
        pagina_proc(dados, d, lg); pagina_mat(dados, d, lg); pagina_index(dados, d, lg); pagina_playbook(dados, d, lg)
        print('  páginas atualizadas:', lg)
