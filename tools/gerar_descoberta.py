"""Gera site/llms.txt e site/sitemap.xml a partir das metas das nove paginas.
Uso: python tools/gerar_descoberta.py   (rodar na raiz do repositorio)"""
import os, re, html, datetime
BASE = 'https://vdse.aboutdigital.com.br'
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
PAGES = ['index.html', 'playbook.html', 'maturidade.html']
def paginas(d): return PAGES + ['procedimentos.html']  # os Procedimentos estão nos três idiomas desde dezembro de 2026
LANGS = [('', 'pt-BR', 'Português'), ('en/', 'en', 'English'), ('es/', 'es-419', 'Español')]
INTEGRAL = {'': ('Texto integral em português', 'as quatro partes em texto, com todas as abas expandidas'),
            'en/': ('Full text in English', 'the four parts as plain text, with every tab expanded'),
            'es/': ('Texto completo en español', 'las cuatro partes en texto, con todas las pestañas expandidas')}
HOJE = datetime.date.today().isoformat()
def url(d, p): return f'{BASE}/{d}' + ('' if p == 'index.html' else p)
def meta(d, p):
    s = open(os.path.join(SITE, d, p), encoding='utf-8').read()
    t = html.unescape(re.search(r'<title>([^<]*)</title>', s).group(1))
    m = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    m = re.sub(r'\s*©.*$', '', m).strip()
    return t, m
# llms.txt (formato llmstxt.org)
L = ['# VDSE · Value-Driven Software Engineering', '',
     '> Método para conceber, desenvolver e comprovar o valor de produtos e serviços digitais baseados em software, '
     'com equipes humanas e agentes de IA sob o mesmo padrão de qualidade. Quatro partes (Framework, Playbook para equipes, '
     'Escala de maturidade e Procedimentos), em português do Brasil, inglês e espanhol da América Latina. '
     'Autor: Fernando “Teco” Sodré, About Digital Inovação em Negócios. Versão 1.4, dezembro de 2026. '
     'Licenças: toda a parte Procedimentos (página, POPs e modelos, inclusive os arquivos Markdown e PDF) é licenciada sob CC BY-NC 4.0; o Framework, o Playbook e a Escala de maturidade têm todos os direitos reservados. Detalhes na seção Licenças, abaixo.', '',
     'As páginas são interativas e parte do conteúdo é montada no navegador. Para leitura por modelos de linguagem, '
     'prefira as versões integrais em texto (llms-full.txt), que trazem o conteúdo de todas as abas.', '',
     'Ao citar, atribua a Fernando “Teco” Sodré · About Digital e indique o endereço da página. '
     'Ensaios do autor: https://tecofernandosodre.substack.com · LinkedIn: https://www.linkedin.com/in/fernandotecosodre/ · Instagram: https://www.instagram.com/teco_sodre/', '']
for d, lang, nome in LANGS:
    L.append(f'## {nome}'); L.append('')
    for p in paginas(d):
        t, m = meta(d, p); L.append(f'- [{t}]({url(d, p)}): {m}')
    L.append(f'- [{INTEGRAL[d][0]}]({BASE}/{d}llms-full.txt): {INTEGRAL[d][1]}')
    L.append('')
POPS_DL = [('01', 'Ambientes', 'Ambientes'), ('02', 'Codificacao-e-revisao', 'Codificação e revisão'), ('03', 'Gestao-de-mudancas', 'Gestão de mudanças'), ('04', 'Pipeline-de-CI-CD', 'Pipeline de CI/CD'), ('05', 'Release-e-reversao', 'Release e reversão'), ('06', 'Fluxo-upstream-e-downstream', 'Fluxo upstream e downstream')]
L += ['## Procedimentos para download (CC BY-NC 4.0)', '',
      'Os seis POPs em Markdown, no formato de documento controlado (controle do documento, procedimento, exigências por nível, registros, matriz de rastreabilidade, histórico de revisões e aprovação). Há também versão em PDF com o mesmo nome e o pacote completo.', '']
L += [f'- [VDSE-POP-{n} · {nome}]({BASE}/procedimentos/downloads/VDSE-POP-{n}-{t}-v1.4.md): Markdown; PDF em {BASE}/procedimentos/downloads/VDSE-POP-{n}-{t}-v1.4.pdf' for n, t, nome in POPS_DL]
L += [f'- [Pacote completo (.zip), com os POPs em Markdown e PDF e os oito modelos]({BASE}/procedimentos/downloads/VDSE-Procedimentos-v1.4-pt-BR.zip)',
      f'- [Procedures in English: the six SOPs in Markdown and PDF and the eight templates (.zip)]({BASE}/procedimentos/downloads/en/VDSE-Procedures-v1.4-en.zip)',
      f'- [Procedimientos en español: los seis POP en Markdown y PDF y las ocho plantillas (.zip)]({BASE}/procedimentos/downloads/es/VDSE-Procedimientos-v1.4-es.zip)', '']
L += ['## Faça e Evite: casos reais verificados (CC BY-NC 4.0)', '',
      'Casos públicos com fonte conferida (incidentes, correções publicadas e boas práticas), ligados aos passos dos POPs e às dimensões da escala. O VDSE não tem parceria comercial com fornecedores.', '',
      f'- [Seção Faça e Evite]({BASE}/procedimentos.html#faca-evite): síntese por POP, cards e fontes',
      f'- [casos.json]({BASE}/procedimentos/casos.json): os 44 casos em dados estruturados (rótulo, POPs e passos, dimensões, ferramentas, fontes, grau, lição)', '']
L += ['## Licenças', '',
      '- Procedimentos: a página https://vdse.aboutdigital.com.br/procedimentos.html, os POPs e os modelos, em HTML, Markdown e PDF, são licenciados sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/. Podem ser copiados, adaptados e compartilhados para fins não comerciais, com crédito a Fernando “Teco” Sodré · About Digital, link para a licença e indicação das alterações. Uso comercial depende de autorização do autor.',
      '- Framework, Playbook e Escala de maturidade: © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios, todos os direitos reservados. Podem ser lidos, resumidos e citados com atribuição e link.', '']
L += ['## Optional', '', f'- [Mapa do site]({BASE}/sitemap.xml)', '- [Substack do autor](https://tecofernandosodre.substack.com)', '']
open(os.path.join(SITE, 'llms.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
# sitemap.xml com alternativas de idioma
X = ['<?xml version="1.0" encoding="UTF-8"?>',
     '<!-- Licenças: /procedimentos.html e /procedimentos/ (POPs e modelos em Markdown e PDF) sob CC BY-NC 4.0, https://creativecommons.org/licenses/by-nc/4.0/ ;',
     '     Framework, Playbook e Escala de maturidade com todos os direitos reservados. Detalhes: https://vdse.aboutdigital.com.br/llms.txt -->',
     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for d, lang, _ in LANGS:
    for p in paginas(d):
        X.append('  <url>'); X.append(f'    <loc>{url(d, p)}</loc>'); X.append(f'    <lastmod>{HOJE}</lastmod>')
        for d2, lang2, _ in [l for l in LANGS if p in paginas(l[0])]:
            X.append(f'    <xhtml:link rel="alternate" hreflang="{lang2}" href="{url(d2, p)}"/>')
        X.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url("", p)}"/>')
        X.append('  </url>')
X.append('</urlset>'); X.append('')
open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write('\n'.join(X))
print('llms.txt e sitemap.xml gerados')
