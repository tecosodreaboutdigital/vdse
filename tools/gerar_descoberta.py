"""Gera site/llms.txt e site/sitemap.xml a partir das metas das nove paginas.
Uso: python tools/gerar_descoberta.py   (rodar na raiz do repositorio)"""
import os, re, html, datetime
BASE = 'https://vdse.aboutdigital.com.br'
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
PAGES = ['index.html', 'playbook.html', 'maturidade.html']
SO_PT = ['procedimentos.html']  # partes que ainda existem só em português
def paginas(d): return PAGES + (SO_PT if d == '' else [])
LANGS = [('', 'pt-BR', 'Português'), ('en/', 'en', 'English'), ('es/', 'es-419', 'Español')]
INTEGRAL = {'': ('Texto integral em português', 'as quatro partes em texto, com todas as abas expandidas'),
            'en/': ('Full text in English', 'the three parts as plain text, with every tab expanded'),
            'es/': ('Texto completo en español', 'las tres partes en texto, con todas las pestañas expandidas')}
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
     'Escala de maturidade e Procedimentos), em português do Brasil; as três primeiras também em inglês e espanhol da América Latina. '
     'Autor: Fernando “Teco” Sodré, About Digital Inovação em Negócios. Versão 1.4 (português), dezembro de 2026; inglês e espanhol na versão 1.3. '
     'Os modelos de documento dos Procedimentos são licenciados sob CC BY 4.0; o restante tem todos os direitos reservados.', '',
     'As páginas são interativas e parte do conteúdo é montada no navegador. Para leitura por modelos de linguagem, '
     'prefira as versões integrais em texto (llms-full.txt), que trazem o conteúdo de todas as abas.', '',
     'Ao citar, atribua a Fernando “Teco” Sodré · About Digital e indique o endereço da página. '
     'Ensaios do autor: https://tecofernandosodre.substack.com', '']
for d, lang, nome in LANGS:
    L.append(f'## {nome}'); L.append('')
    for p in paginas(d):
        t, m = meta(d, p); L.append(f'- [{t}]({url(d, p)}): {m}')
    L.append(f'- [{INTEGRAL[d][0]}]({BASE}/{d}llms-full.txt): {INTEGRAL[d][1]}')
    L.append('')
L += ['## Optional', '', f'- [Mapa do site]({BASE}/sitemap.xml)', '- [Substack do autor](https://tecofernandosodre.substack.com)', '']
open(os.path.join(SITE, 'llms.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
# sitemap.xml com alternativas de idioma
X = ['<?xml version="1.0" encoding="UTF-8"?>',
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
