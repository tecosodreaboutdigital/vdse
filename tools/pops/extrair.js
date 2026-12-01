() => {
  const T = s => (s || '').replace(/\s+/g, ' ').trim();
  const limpo = el => { const c = el.cloneNode(true); c.querySelectorAll('.tip').forEach(t => t.remove()); return c; };
  const txt = el => T(limpo(el).textContent);
  const refs = {};
  document.querySelectorAll('[id^="pf-"]').forEach(li => {
    const n = li.id.replace('pf-', ''); const a = li.querySelector('a[href^="http"]');
    refs[n] = { texto: T(li.textContent).replace(/\s*↩.*$/, ''), url: a ? a.href : '' };
  });
  const pops = [];
  document.querySelectorAll('article[id^="pop-"]').forEach(art => {
    const c = limpo(art);
    const cab = c.firstElementChild;
    const titulo = T(cab.querySelector('h3').textContent);
    const sobre = T(cab.querySelector('span').textContent);
    const dim = cab.querySelector('a[href*="maturidade"]');
    const P = { id: art.id, titulo, sobre, dimensao: dim ? dim.getAttribute('href') : '' };
    const filhos = [...c.children];
    const porRotulo = r => { const e = filhos.find(f => T(f.textContent).startsWith(r)); return e ? T(e.textContent).slice(r.length).trim() : ''; };
    P.objetivo = porRotulo('Objetivo.'); P.escopo = porRotulo('Escopo.');
    P.criterios = porRotulo('Critérios de saída.'); P.normas = porRotulo('Normas de referência.');
    P.modelos = porRotulo('Modelos.');
    P.papeis = {};
    c.querySelectorAll('div > span:first-child').forEach(sp => {
      const r = T(sp.textContent);
      if (['EXECUTA', 'APROVA', 'AUDITA', 'ENTRADAS'].includes(r) && sp.nextElementSibling) P.papeis[r] = T(sp.nextElementSibling.textContent);
    });
    P.passos = [...c.querySelectorAll('ol > li')].map(li => {
      const b = li.querySelector('b'); const rot = b ? T(b.textContent).replace(/\.$/, '') : '';
      const corpo = T(li.textContent).replace(/^\d+\s*/, '').replace(b ? T(b.textContent) : '', '').trim();
      return { rotulo: rot, texto: corpo };
    });
    P.niveis = [...c.querySelectorAll('.lvcol')].map(col => {
      const cabec = T(col.firstElementChild.textContent).replace(/\s*(EXIGIDO|PRÓXIMO NÍVEL|PLANO)\s*$/, '');
      const itens = [...col.querySelectorAll('li')].map(li => {
        const t = T(li.textContent); const rec = t.includes('◇');
        return { texto: T(t.replace(/◇\s*recomendado/, '').replace('◇', '')), recomendado: rec };
      });
      return { nivel: cabec, itens };
    });
    const lista = rotulo => {
      const sp = [...c.querySelectorAll('span')].find(s => T(s.textContent) === rotulo);
      if (!sp) return [];
      const ul = sp.parentElement.querySelector('ul'); if (!ul) return [];
      return [...ul.querySelectorAll('li')].map(li => {
        const b = li.querySelector('b'); const t = T(li.textContent);
        return b ? { nome: T(b.textContent).replace(/\.$/, ''), texto: t.replace(T(b.textContent), '').trim() } : { nome: t, texto: '' };
      });
    };
    P.registros = lista('REGISTROS E EVIDÊNCIAS');
    P.indicadores = lista('INDICADORES').map(x => x.nome);
    P.matriz = [...c.querySelectorAll('table tbody tr')].map(tr => [...tr.children].map(td => T(td.textContent)));
    const glo = {};
    art.querySelectorAll('.gl').forEach(g => {
      const tip = g.querySelector('.tip'); if (!tip) return;
      let termo = T([...g.childNodes].filter(n => n !== tip).map(n => n.textContent).join(''));
      const lk = tip.querySelector('a[href^="#g-"]'); const ge = lk ? document.getElementById(lk.getAttribute('href').slice(1)) : null;
      if (ge) { const nome = T(ge.textContent).split(' · ')[0]; if (nome && nome.length < 60) termo = nome; }
      const def = T(tip.textContent).replace(/\[\+\]\s*$/, '').trim();
      if (termo && !glo[termo.toLowerCase()]) glo[termo.toLowerCase()] = { termo, def };
    });
    P.termos = Object.values(glo);
    P.citas = [...new Set([...art.querySelectorAll('a.cite')].map(a => (a.getAttribute('href') || '').replace('#pf-', '')))];
    pops.push(P);
  });
  const aviso = [...document.querySelectorAll('h3')].find(h => T(h.textContent).startsWith('Os procedimentos geram evidências'));
  const avisoP = [...document.querySelectorAll('p')].find(p => txt(p).startsWith('Os POPs do VDSE ajudam'));
  return { refs, pops, aviso: avisoP ? txt(avisoP) : '', avisoTitulo: aviso ? T(aviso.textContent) : '' };
}
