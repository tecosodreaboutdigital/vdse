"""Ajustes de revisão da versão 1.4 (01/12/2026), aplicados ao site em português e às fontes
do Claude Design. Idempotente: troca só o que ainda estiver no texto antigo.
Uso: python tools/ajustes_1_4.py
"""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PT = ['site/index.html', 'site/playbook.html', 'site/maturidade.html', 'site/procedimentos.html',
      'fonte-claude-design/Main.dc.html', 'fonte-claude-design/Playbook.dc.html',
      'fonte-claude-design/Maturidade.dc.html', 'fonte-claude-design/Procedimentos.dc.html']

GERAIS = [
    # versão 1.4 nas partes em português
    ('Versão 1.3 · nov. 2026', 'Versão 1.4 · dez. 2026'),
    ('Versão 1.3, novembro de 2026', 'Versão 1.4, dezembro de 2026'),
    ('O glossário é comum às três partes do VDSE: framework, playbook e escala de maturidade.',
     'O glossário é comum às quatro partes do VDSE: framework, playbook, escala de maturidade e procedimentos.'),
]
DO_PROC = [
    # itens com ◇ passam a recomendados (decisão do Teco, opção b)
    ('<span title="Complemento operacional, proposto para a próxima revisão da escala" style="color: #A9541F">◇</span>',
     '<span title="Recomendado: ainda não consta da escala de maturidade e será proposto na próxima revisão" '
     'style="color: #A9541F; white-space: nowrap; font-size: 12.5px; font-weight: 600">◇ recomendado</span>'),
    ('Os itens marcados com ◇ detalham, em nível operacional, o que a escala de maturidade exige e serão propostos '
     'para a próxima revisão da escala. Os demais itens repetem a escala.',
     'Os itens marcados com “◇ recomendado” detalham, em nível operacional, o que a escala de maturidade pede, mas '
     'ainda não constam dela: são recomendações, que serão propostas na próxima revisão da escala. Os demais itens '
     'repetem a escala e são exigidos no nível indicado. Na matriz de cada POP, o nível dos passos ligados a esses '
     'itens também é recomendado.'),
    ('<th style="padding: 12px 16px">EXIGIDO A PARTIR DO</th>', '<th style="padding: 12px 16px">A PARTIR DO NÍVEL</th>'),
    # sem a construção "X, e não Y"
    ('e por isso a leitura parte do processo, e não do nível.', 'e por isso a leitura começa pelo processo.'),
    ('Mudanças no próprio sistema de gestão, e não no produto, seguem',
     'Mudanças no próprio sistema de gestão, como a revisão de um procedimento ou de uma política, seguem'),
]

for rel in PT:
    p = os.path.join(RAIZ, rel)
    s = open(p, encoding='utf-8', newline='').read()
    feitos = []
    for a, b in GERAIS + DO_PROC:  # o índice de busca repete textos de todas as partes
        n = s.count(a)
        if n:
            s = s.replace(a, b)
            feitos.append(n)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(rel, 'trocas:', sum(feitos), feitos)
