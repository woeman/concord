// The Hint Council on screen: a small panel, opened by the Hint button in match 1 and shut by it. It never opens by itself, plays
// nothing, and stands on open ground (link/clear.js). What it says is council/mind.js.
(() => {
  const C = window.CONCORD, M = window.COUNCIL; if (!C?.session || !M) return;
  const name=k=>{const f=S.f[S.hi];return k==='treasurer'?personOf(f,'treas').name:k==='marshal'?MARSH.find(x=>x.id===f.marsh)?.name:k==='chancellor'?personOf(f,'ch').name:''};
  const svg = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  // stand-in signs until ChatGPT's pictures come: a picture named here takes the sign's place (helpers/HINT-COUNCIL-ART.md)
  const ART = { treasurer: '', marshal: '', chancellor: '', scribe: '' };
  const SIGN = {
    treasurer: svg('<circle cx="12" cy="12" r="8.500"/><circle cx="12" cy="12" r="5.500"/><path d="M12 8.500v7M9.800 10.300h4.400M9.800 13.700h4.400"/>'),
    marshal: svg('<path d="M12 3l7.500 2.500v5.500c0 5-3.200 8.200-7.500 10-4.300-1.800-7.500-5-7.500-10V5.500z"/><path d="M12 7v9.500M8 11h8"/>'),
    chancellor: svg('<path d="M4 18.500h16M4.500 15.500 3.500 7l4.700 3.700L12 4.500l3.800 6.200L20.500 7l-1 8.500z"/>'),
    scribe: svg('<path d="M6 4h12v16H6zM9 8h1.500M12 8h3M9 11.500h4M14.800 11.500h.700M9 15h2"/>'),
  };
  const face = k => { const g = C.GUESTS[k], pic = g ? `../Agora/art/h/${g.face}.webp` : ART[k]; return `<span class="cc-face cc-${g ? 'guest' : k}">${pic ? `<img src="${new URL(pic, C.base).href}" alt="">` : SIGN[k]}</span>`; };
  const LEVEL = ['', 'Plain', 'Clear', 'Far-sighted'], NEXT = ['', 'Beat a rival at court and it sees more', 'Beat another and it can forecast', ''];
  let el = null, was = '', key = '', asked = false, hint = null, seen = {}, mark = null, on = -1, going = 0, details = false, shelved = -1;
  // A Fold has a touch screen even when its unfolded CSS width resembles a small laptop.
  const compact = () => matchMedia('(max-width: 1100px) and (pointer: coarse), (max-width: 520px)').matches;
  function form() { if (el) { el.toggleAttribute('data-compact', compact()); el.toggleAttribute('data-details', details); } }
  // The player explicitly asked to read the council. If the province leaves a strip too
  // shallow to read recommendations, temporarily shelve it and provide an obvious return.
  // Preserve the actual province selection and never play an action from the council.
  function cramped() {
    if (el.dataset.clear === 'wait') return true;
    const rows=el.querySelectorAll('.cc-row'), r=el.getBoundingClientRect(), first=el.querySelector('.cc-row strong');
    const required=details?Math.min(el.scrollHeight+10, rows.length>1?315:210):el.scrollHeight+1;
    return (!details && el.scrollHeight>el.clientHeight+2) || r.height<required || !!first && first.getBoundingClientRect().bottom>r.bottom-12;
  }
  function reflow() { delete el.dataset.size; el.style.removeProperty('--councilh'); C.clear?.(); }
  function room() {
    C.clear?.();
    if (!shown() || !compact() || !cramped()) return;
    if (S.sel >= 0) {
      shelved = S.sel; pickTerr(S.sel);
      draw(); reflow();
    }
    if (cramped() && typeof sideTab !== 'undefined' && sideTab) { openTab(sideTab); reflow(); }
    if (el.dataset.clear === 'wait') { el.dataset.size='small'; C.clear?.(); }
  }
  const shown = () => !!el && !el.hidden, level = () => Math.max(1, Math.min(3, S.concord?.sight || 1)), agora = () => C.others().includes('agora') && !C.standing('agora')?.over;
  const now = () => typeof S !== 'undefined' && !!S && S.easy && S.hi >= 0 && !S.over && myTurn();

  // the land a line is about, ringed on the map while you point at it
  function ring(p) {
    on = p; cancelAnimationFrame(going); if (p < 0) return void (mark && (mark.style.display = 'none'));
    if (!mark) { mark = document.createElement('div'); mark.id = 'concordMark'; mark.setAttribute('aria-hidden', 'true'); } document.getElementById('mapwrap').append(mark);
    const go = () => { if (on < 0) return; const q = C.spotOf?.(on); mark.style.display = q ? '' : 'none'; if (q) mark.style.transform = `translate(${q[0].toFixed(1)}px,${q[1].toFixed(1)}px) translate(-50%,-50%)`; going = requestAnimationFrame(go); }; go();
  }
  const id = m => m ? m.k + m.p + (m.from ?? '') : '';
  // the Far-sighted line, when the worker has it: with the move, and as things stand for land that is already yours
  function far(m) {
    const f = seen[id(m)]; if (level() < 3) return ''; if (f === undefined) return '<i class="cc-far">Looking ahead…</i>'; if (!f) return '';
    const a = M.ten(f[0]), b = f[1] === undefined ? a : M.ten(f[1]), last = S.round >= S.maxRounds ? 'at the end' : 'next turn';
    return `<i class="cc-far">${m.k === 'attack' ? `Yours ${last}` : `Still yours ${last}`}: ${a} in 10${a !== b ? `, against ${b} without it` : ''}.</i>`;
  }
  function look(sitting) {
    const board = key, want = sitting.real.map(r => r.m).filter(m => seen[id(m)] === undefined); if (level() < 3 || !want.length) return;
    const asks = want.flatMap(m => S.pv[m.p].o === S.hi ? [{ p: m.p, m }, { p: m.p, m: null }] : [{ p: m.p, m }]);
    C.forecast(asks).then(out => { if (board !== key) return; let i = 0; for (const m of want) { const two = S.pv[m.p].o === S.hi; seen[id(m)] = out && out.slice(i, i + (two ? 2 : 1)); i += two ? 2 : 1; } if (shown()) { draw(); room(); } });
  }
  const board = () => JSON.stringify([S.round, S.turn, S.f.map(f => f.res), S.pv.map(v => [v.o, v.a, v.sp, v.mk]), S.crown?.p, S.concord?.sight, S.concord?.guest]);

  function draw() {
    const me = S.hi, t = M.sit(me), n = level(), sage = C.GUESTS[S.concord?.guest] ? S.concord.guest : '', who = sage ? `After ${C.GUESTS[sage].name}` : 'The Under-Scribe';
    const comp=M.compatibility(me,t.real.map(r=>r.m));
    const row = r => {
      const names = r.seats.map(k => M.SEATS[k][0]+' · '+(name(k)||'')), m = r.m, wants = r.seats.length === 1 ? M.SEATS[r.seats[0]][1] : r.seats.length === 3 ? 'all agree' : 'agree';
      const head = `<span class="cc-faces">${r.seats.map(face).join('')}</span><span class="cc-who"><b>${esc(names.join(', '))}</b> ${wants}</span>`;
      const otherRole=other=>t.real.find(x=>M.does(x.m)===other)?.seats.map(k=>M.SEATS[k][0]).join(' / ')||other;
      const conflict=m?comp.pairs.filter(x=>['tradeoff','shared'].includes(x.state)&&[x.a,x.b].includes(M.does(m))).map(x=>{const other=x.a===M.does(m)?x.b:x.a;return 'OR '+otherRole(other)}):[];
      const cost=m?({claim:claimCost,market:marketCost,army:recruitCost})[m.k]?.(me):null;
      const pay=m?(m.k==='attack'?'No goods · '+Math.round(m.pr*100)+'% win':RES.filter(k=>cost?.[k]).map(k=>cost[k]+' '+RN[k]).join(' · ')+(m.tr.length?' · bank trade needed':'')):'';
      return m ? `<button class="cc-row" data-m="${m.p}">${head}<strong>${esc(M.does(m))}</strong><span class="cc-reason">${r.seats.map(k=>esc(M.reason(me,m,k))).join(" ")}</span><span class="cc-shortcost">${esc(pay)}${conflict.length?'<span class="cc-or"> · '+esc(conflict.join(' · '))+'</span>':''}</span>${conflict.length?'<span class="cc-conflict">'+esc(conflict.join(' · '))+'</span>':''}<span class="cc-say">${esc(M.plain(me, m))}${n > 1 ? ` <em>${esc(M.clear(me, m))}</em>` : ''}${far(m)}</span></button>` : `<div class="cc-row cc-none">${head.replace(wants + '</span>', '</span>')}<span class="cc-reason">${r.seats[0]==='marshal'?'No urgent reinforcement or safe attack.':r.seats[0]==='treasurer'?'No worthwhile affordable expansion.':'Save for more points.'}</span><span class="cc-say">${r.seats[0]==='marshal'?'No defensible fight or urgent reinforcement worth recommending.':r.seats[0]==='treasurer'?'No affordable expansion or market with enough expected income.':'Save for a stronger route to points.'}</span></div>`;
    };
    const d = t.danger, warn = d ? `<button class="cc-warn" data-m="${d.p}"><b>All three:</b> ${esc(P[d.p].n)}, ${d.cap ? 'your capital' : 'where you hold the crown'}, is ${threatAt(me, d.p) > 0 ? 'outnumbered' : 'only just matched'}. ${d.m ? 'You can raise an army there now.' : 'You can’t afford an army there yet.'}${S.round < DIFF.gentle.start ? ` Rivals can’t raid before round ${DIFF.gentle.start}.` : ''}</button>` : '';
    const rows = (t.none ? `<p class="cc-save">No council move. ${esc(HINT.pick(me).t)}</p>` : '') + t.rows.sort((a, b) => !a.m - !b.m).map(row).join('');
    const talk = !t.none && !(t.agree) ? `<div class="cc-sage"><button data-c="ask" aria-expanded="${asked}">${face(sage || 'scribe')}<span>${asked ? who : `What are they arguing about?<small>${who}</small>`}</span></button>${asked ? `<p>${esc(M.weigh(me, t, sage))}</p>` : ''}</div>` : '';
    const conflicts=comp.pairs.filter(x=>['tradeoff','shared'].includes(x.state));
    const loss=conflicts.length===1&&conflicts[0].state==='tradeoff'?conflicts[0].text.replace('Choose one this turn: ','').replace('; available bank trades cannot cover the whole bill.','; bank cannot cover both.'):conflicts.length===1?conflicts[0].text:'OR marks advice that cannot both be taken now.';
    const budget=comp.pairs.length?'<div class="cc-budget"><strong>'+esc(conflicts.length?'Choose between marked advice':comp.title)+'</strong>'+(comp.note?'<small>'+esc(comp.note)+'</small>':conflicts.length?'<small>'+esc(loss)+'</small>':'')+'</div>':'';
    const bill=comp.pairs.length?'<div class="cc-bill"><small>On hand: '+esc(comp.stock)+'</small>'+(comp.bill?'<small>Combined bill: '+esc(comp.bill)+'</small>':'')+'</div>':'';
    const back=shelved>=0?'<button class="cc-back" data-c="back" aria-label="Return to '+esc(P[shelved].n)+' province card">← Land</button>':'';
    const comparisons=comp.pairs.length?'<div class="cc-pairs">'+comp.pairs.map(x=>'<p data-pair="'+x.state+'"><b>'+esc(x.a)+' + '+esc(x.b)+'</b><br>'+esc(x.bill)+' · '+esc(x.text)+'</p>').join('')+'</div>':'';
    const html = `<header><h2>Your council</h2><span class="cc-level" title="${agora() ? NEXT[n] : ''}"><i data-n="${n}"></i>${LEVEL[n]}</span>${back||'<button data-c="one" class="cc-quick" aria-label="Just show me one move">One move</button>'}<button data-c="details" aria-expanded="${details}">${details ? 'Summary' : 'Details'}</button><button data-c="shut" aria-label="Close the council">×</button></header>${warn}${budget}<div class="cc-rows">${rows}</div>${bill}<p class="cc-instruct">Tap advice to inspect the province; you decide the action.</p>${comparisons}${talk}<footer><button data-c="one">Just show me one move</button></footer>`;
    if (html !== was) { const f = el.contains(document.activeElement) ? [...el.querySelectorAll('button')].indexOf(document.activeElement) : -1; el.innerHTML = was = html; if (f >= 0) (el.querySelectorAll('button')[f] || el.querySelector('button')).focus({ preventScroll: true }); C.clear?.(); }
    look(t);
  }
  function make() {
    el = document.createElement('section'); el.id = 'concordCouncil'; el.hidden = true; el.setAttribute('aria-label', 'Your council’s advice'); document.body.append(el);
    const over = e => { const b = e.target.closest?.('[data-m]'); ring(b ? +b.dataset.m : -1); }; el.addEventListener('pointerover', over); el.addEventListener('focusin', over); el.addEventListener('pointerleave', () => ring(-1)); el.addEventListener('focusout', () => ring(-1));
    el.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); shut(); document.getElementById('hintBtn')?.focus(); } });
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return; SFX.play('click');
      if (b.dataset.m) { const p = +b.dataset.m; if (compact()) shut(false); if (S.sel !== p) pickTerr(p); centreOn(p); } // as the old hint does: the land's own card has the button that plays it
      else if (b.dataset.c === 'back') { shut(); document.getElementById('hintBtn')?.focus({preventScroll:true}); } else if (b.dataset.c === 'details') { details = !details; form(); if (!details && shelved >= 0 && S.sel < 0) { const p = shelved; shelved = -1; pickTerr(p); } draw(); room(); } else if (b.dataset.c === 'ask') { asked = !asked; draw(); } else if (b.dataset.c === 'one') { shut(); hint(); } else shut();
    });
  }
  function shut(restore = true) {
    if (!shown()) return;
    el.hidden = true; was = ''; ring(-1);
    const b = document.getElementById('hintBtn'); b?.setAttribute('aria-expanded', 'false');
    const p = shelved; shelved = -1;
    if (restore && p >= 0 && now() && S.sel < 0) pickTerr(p);
  }
  C.council = {
    shown,
    open(h) { hint = h; SFX.play('click'); if (shown()) return shut(); if (!el) make(); key = board(); seen = {}; asked = false; details = false; shelved = -1; delete el.dataset.size; form(); el.hidden = false; el.style.removeProperty('--councilh'); el.scrollTop=0; draw(); room(); document.getElementById('hintBtn')?.setAttribute('aria-expanded', String(shown())); },
    again() { if (!shown()) return; if (!now()) return shut(); const k = board(); if (k === key) return; if (JSON.parse(k)[0] !== JSON.parse(key)[0]) asked = false; key = k; seen = {}; draw(); room(); }, // after every move
  };
  // A narrow viewport can temporarily shelve a province; restore the same
  // selection when the player unfolds. room() may safely shelve it again if
  // the wider viewport still cannot hold the province and all advice at once.
  let resizeFrame = 0;
  addEventListener('resize', () => {
    cancelAnimationFrame(resizeFrame);
    resizeFrame = requestAnimationFrame(() => {
      if (!el) return;
      delete el.dataset.size; el.style.removeProperty('--councilh'); form();
      if (!shown()) return;
      if (shelved >= 0 && S.sel < 0 && now() && innerWidth >= 520) {
        const p = shelved; shelved = -1; pickTerr(p); draw(); reflow();
      }
      room();
    });
  });
  // Map selection outside the council keeps the selected province as the primary task.
  // Never leave a hidden 'waiting' council with its Hint button marked expanded.
  document.addEventListener('click', e => {
    if (!shown() || !compact() || el.contains(e.target) || e.target.closest?.('#hintBtn,#concordHintMode')) return;
    if (S.sel >= 0 && e.target.closest?.('#mapwrap,#card,#drawer')) shut();
  });
  document.head.append(Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL('council/council.css?v=councilfocus2', C.base).href }));
})();
