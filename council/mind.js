// The Hint Council of match 1: what each officer advises, and what the argument is about. No screen code, and nothing here
// plays a move or rolls a die. It reads the board through Vassalia's own functions, so every number is the game's.
//   Treasurer   goods back over the rest of the game      blind to armies next door
//   Marshal     safe borders and fights you should win    blind to what it costs in growth
//   Chancellor  points on the last day                    blind to income
// Each is biased on purpose. tests/council.mjs checks that obeying any one of them all game does worse than Vassalia's own hint,
// and that every move is legal. council/panel.js shows it; council/NOTES.md says why it is this way.
window.COUNCIL = (() => {
  const SEATS = { treasurer: ['Treasurer', 'wants goods'], marshal: ['Marshal', 'wants safety'], chancellor: ['Chancellor', 'wants points'] };
  const sum = c => RES.reduce((a, r) => a + (c[r] || 0), 0), COST = { claim: () => claimCost, market: () => marketCost, army: () => recruitCost };
  const cost = (me, m) => COST[m.k] ? COST[m.k]()(me) : {}, left = () => S.maxRounds - S.round;
  const raids = () => DIFF.gentle.start, soon = () => EASY_RULES.raidSoon();
  const wet = p => !!S.concord?.wet?.ps.includes(p), crownAt = p => !!S.crown && S.crown.p === p;
  // goods this land should pay from now to the last turn. Every living house's roll can bring its number up; water stops it for a round, then leaves 2 Food
  const pays = (p, per) => per * pips(S.pv[p].num) / 36 * S.f.filter(f => f.alive).length * Math.max(0, left() - (wet(p) ? 1 : 0));
  const worth = p => 1 + (isKey(p) ? 3 : 0) + (isCap(p) ? 2 : 0) + (S.pv[p].mk ? 1 : 0) + (crownAt(p) ? S.crown.v : 0); // points that go with the land
  const region = (me, p) => { const l = REGP[P[p].r] || [], n = l.filter(q => q !== p && S.pv[q].o === me).length; return { whole: l.length > 0 && n === l.length - 1, share: l.length ? n / l.length : 0 }; };
  const strongest = (me, p) => hostileAdj(me, p).sort((a, b) => S.pv[b].a - S.pv[a].a)[0]; // the rival land next door with most armies
  // the best chance any neighbour has of taking `p`, with the armies it has now, if you had `more` there
  const risk = (me, p, more = 0) => hostileAdj(me, p).reduce((b, q) => { const [x, y] = bonuses(S.pv[q].o, p), pr = winProb(Math.max(0, S.pv[q].a - 1), S.pv[p].a + more, x, y); return pr > b.pr ? { pr, q } : b; }, { pr: 0, q: -1 });

  // every move worth a word that you can make now, counting trades with the bank
  function moves(me) {
    const out = [], plan = {}, cap = S.f[me].cap; for (const k in COST) plan[k] = HINT.plan(me, COST[k]()(me));
    const price = k => sum(COST[k]()(me)) + plan[k].length * (tradeRate(me) - 1), add = (k, p, o) => out.push({ k, p, tr: plan[k] || [], price: COST[k] ? price(k) : 0, goods: 0, points: 0, safe: -9, ...o });
    for (let p = 0; p < NP; p++) {
      const v = S.pv[p];
      if (v.o === -1 && adjOwned(me, p) && plan.claim) { const r = region(me, p); add('claim', p, { goods: pays(p, isKey(p) ? 2 : 1) + (wet(p) ? 2 : 0), points: worth(p) + (r.whole ? 3 : 0), share: r.share }); }
      if (v.o !== me) continue;
      if (!v.mk && !unsettled(p) && plan.market) add('market', p, { goods: pays(p, 1), points: 1, share: 0 });
      const foes = hostileAdj(me, p), t = foes.length ? threatAt(me, p) : -9;
      if (foes.length && plan.army) {
        const crown = S.crown && P[p].adj.includes(S.crown.p) && S.pv[S.crown.p].o >= 0 && S.pv[S.crown.p].o !== me && relOf(me, S.pv[S.crown.p].o) === 0 && S.pv[S.crown.p].a - v.a <= 2;
        add('army', p, { safe: t + worth(p) * .3, threat: t, points: crown ? S.crown.v * .5 : 0, storm: !!crown, share: 0 });
      }
      const n = ready(p); if (n) for (const q of foes) {
        if (p === cap && foes.some(z => z !== q)) continue; // never empty your capital beside another rival
        const [x, y] = bonuses(me, q), pr = winProb(n, S.pv[q].a, x, y); if (pr >= .6) add('attack', q, { from: p, pr, n, goods: pays(q, isKey(q) ? 2 : 1) * pr, points: worth(q) * pr * 1.5, safe: 3 + pr * 3, share: 0 });
      }
    }
    return out;
  }
  const top = (l, f) => { let b = null, n = -Infinity; for (const m of l) { const v = f(m); if (v !== null && v > n) { b = m; n = v; } } return b; };
  const PICK = {
    treasurer: l => top(l, m => (m.k === 'claim' || m.k === 'market') && m.goods >= .25 ? m.goods - m.price * .5 : null),
    marshal: l => top(l, m => m.k === 'attack' || m.k === 'army' && m.threat >= (soon() ? -1 : 0) ? m.safe : null),
    chancellor: l => top(l, m => m.points > 1 || m.points > 0 && (left() < 3 || m.share >= .5) ? m.points - m.price * .05 + m.share * .5 + pips(S.pv[m.p].num) * .01 : null),
  };
  const same = (a, b) => !!a && !!b && a.k === b.k && a.p === b.p && (a.k !== 'attack' || a.from === b.from);

  // the whole sitting: each officer's move or null, the danger everybody names first, and how much of it is a real argument
  function sit(me) {
    const l = moves(me), says = Object.keys(SEATS).map(seat => ({ seat, m: PICK[seat](l) })), rows = [];
    // In a peaceful opening, the marshal can endorse the same actual settlement as both civilian officers.
    const [treas, marsh, chanc] = says;
    if (!marsh.m && !soon() && treas.m?.k === 'claim' && same(treas.m, chanc.m) && !hostileAdj(me, treas.m.p).length) marsh.m=treas.m;
    for (const s of says) { const r = s.m && rows.find(r => same(r.m, s.m)); if (r) r.seats.push(s.seat); else rows.push({ seats: [s.seat], m: s.m }); }
    const real = rows.filter(r => r.m), cap = S.f[me].cap, bar = soon() ? 0 : 1;
    const danger = [cap, S.crown ? S.crown.p : -1].filter((p, i, a) => p >= 0 && a.indexOf(p) === i && S.pv[p].o === me && hostileAdj(me, p).length && threatAt(me, p) >= bar).sort((a, b) => threatAt(me, b) - threatAt(me, a))[0];
    // two moves of one kind with nothing between them: say so, and do not dress it up as a choice
    const a = real[0]?.m, b = real[1]?.m, even = real.length === 2 && a.k === b.k && a.k !== 'army' && Math.abs(a.points - b.points) < .5 && Math.abs(a.goods - b.goods) < .5;
    return { rows, real, says, even, agree: real.length === 1 && real[0].seats.length === 3, danger: danger === undefined ? null : { p: danger, cap: danger === cap, m: l.find(m => m.k === 'army' && m.p === danger) || null }, none: !real.length };
  }

  // ---------- the words ----------
  const NUM = n => { const w = pips(n); return `${n === 8 || n === 11 ? 'an' : 'a'} ${n}, ${w >= 5 ? 'often rolled' : w >= 3 ? 'sometimes rolled' : 'rarely rolled'}`; };
  const ten = x => Math.max(0, Math.min(10, Math.round(x * 10))), pt = n => `${n} point${n === 1 ? '' : 's'}`, and = l => l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1];
  const times = x => { const n = ten(x); return n === 0 ? 'hardly ever' : n === 10 ? 'nearly every time' : `${n} time${n === 1 ? '' : 's'} in 10`; };
  const does = m => m.k === 'claim' ? `Settle ${P[m.p].n}` : m.k === 'market' ? `Build a market in ${P[m.p].n}` : m.k === 'army' ? `Raise an army in ${P[m.p].n}` : `Attack ${P[m.p].n} from ${P[m.from].n}`;
  const bill = (me, m) => `Costs ${and(RES.filter(r => cost(me, m)[r]).map(r => `${cost(me, m)[r]} ${RN[r]}`))}.${m.tr.length ? ` First trade ${HINT.tradeWords(me, m.tr)} in the Market.` : ''}`;
  // Plain, and always given: the cost, the gain, the odds, and any trade it needs
  function plain(me, m) {
    if (m.k === 'attack') return `Free. You win ${times(m.pr)}. ${m.n === 1 ? 'The army' : `All ${m.n} armies`} you send ${m.n === 1 ? 'is' : 'are'} lost if you don’t.`;
    if (m.k === 'army') { const q = strongest(me, m.p), a = risk(me, m.p), b = risk(me, m.p, 1); return `${bill(me, m)} ${m.storm ? `The crown is next door, worth ${pt(S.crown.v)}, and this is a step towards taking it.` : ten(a.pr) ? `An attack from ${P[a.q].n} would win ${times(a.pr)}. With this, ${times(b.pr)}.` : `${P[q].n} next door has ${S.pv[q].a} arm${S.pv[q].a === 1 ? 'y' : 'ies'}, but could not take it today.`}`; }
    const n = m.k === 'market' ? 1 : worth(m.p), whole = m.k === 'claim' && region(me, m.p).whole;
    return `${bill(me, m)} ${pt(n + (whole ? 3 : 0))}${whole ? `, with all of ${MAPD.reg[P[m.p].r]}` : isKey(m.p) && m.k === 'claim' ? ' (key land)' : ''}. Pays on ${NUM(S.pv[m.p].num)}.${wet(m.p) ? ' It is under water this round.' : ''}`;
  }
  // Clear: what it should earn, and which rival could undo it
  function clear(me, m) {
    const q = strongest(me, m.p), o = q === undefined ? '' : `${theName(S.pv[q].o)} could undo it: ${S.pv[q].a} arm${S.pv[q].a === 1 ? 'y' : 'ies'} next door in ${P[q].n}.`, g = Math.round(m.goods);
    return `${m.k === 'army' ? '' : g < 1 ? 'Should earn less than 1 good by the end. ' : `Should earn about ${g} good${g === 1 ? '' : 's'} by the end. `}${o || 'No rival touches it.'}`;
  }

  // ---------- the philosopher ----------
  // They never name a winner. First what you can afford together, which is most of what people miss; then one question, asked in
  // the way the thinker argued. The Under-Scribe says it, "after" them: no real thinker speaks in Concord.
  const total = (me, l) => l.reduce((a, m) => { const c = cost(me, m); for (const r of RES) a[r] = (a[r] || 0) + (c[r] || 0); return a; }, {});
  const both = (me, l) => !!HINT.plan(me, total(me, l));
  // Read-only pair check: pay the combined bill up-front through the game's real market plan.
  // Combat is conditional, never an unconditional promise that the next attack remains legal.
  function compatibility(me, l) {
    const pair=(a,b)=>{
      if(a.k==='attack'&&b.k==='attack'&&a.from===b.from) return {state:'shared',text:'Same ready armies in '+P[a.from].n+' — choose one attack first.'};
      if(a.k==='attack'&&b.k==='attack'&&a.p===b.p) return {state:'conditional',text:'Same target: a successful first attack makes the other unnecessary.'};
      if(a.k===b.k&&a.p===b.p&&(a.k!=='attack'||a.from===b.from))return {state:'same',text:'Same move — do it once.'};
      if(!both(me,[a,b])) {
        const demand=total(me,[a,b]), stock=S.f[me].res;
        const missing=RES.filter(r=>(demand[r]||0)>stock[r]).map(r=>((demand[r]||0)-stock[r])+' '+RN[r]).join(', ');
        return {state:'tradeoff',text:'Choose one this turn: short '+missing+' before swaps; available bank trades cannot cover the whole bill.'};
      }
      if(a.k==='attack'||b.k==='attack') return {state:'conditional',text:'Budget fits; the battle may change the next move.'};
      return {state:'compatible',text:'Both fit the current budget.'};
    };
    const words=c=>RES.filter(r=>c[r]).map(r=>c[r]+' '+RN[r]).join(' · ');
    const pairs=l.flatMap((a,i)=>l.slice(i+1).map(b=>({...pair(a,b),a:does(a),b:does(b),bill:words(total(me,[a,b]))||'Free'})));
    let title=l.length<2?'One move on the table':pairs.every(x=>x.state==='compatible')&&both(me,l)?'Compatible':pairs.every(x=>['shared','tradeoff'].includes(x.state))?'Choose one':'Trade-offs to weigh';
    const sum=total(me,l), bill=RES.filter(r=>sum[r]).map(r=>sum[r]+' '+RN[r]).join(' · '), plan=HINT.plan(me,sum);
    const note=l.length===3&&pairs.every(x=>x.state==='compatible')&&!plan?'Any two fit, but not all three.':plan?.length?'Bank swaps: '+HINT.tradeWords(me,plan)+'.':'';
    return {title,bill,note,pairs,stock:words(S.f[me].res)||'None'};
  }
  const short = m => m.k === 'claim' ? `settle ${P[m.p].n}` : m.k === 'market' ? `build in ${P[m.p].n}` : m.k === 'army' ? `arm ${P[m.p].n}` : `attack ${P[m.p].n}`;
  function afford(me, l) {
    if (l.length < 2) return '';
    if (both(me, l)) return `You can afford ${l.length === 2 ? 'both' : 'all three'} this turn.`;
    const pairs = l.flatMap((a, i) => l.slice(i + 1).map(b => [a, b])).filter(x => both(me, x));
    if (!pairs.length) return 'You can afford only one of these this turn.';
    if (pairs.length === 3) return 'You can afford any two of these, but not all three.';
    if (pairs.length === 1) return `You can ${short(pairs[0][0])} and ${short(pairs[0][1])}, but not all three.`;
    const hub = pairs[0].find(m => pairs[1].includes(m)), [x, y] = l.filter(m => m !== hub); return `You can ${short(hub)}, then either ${short(x)} or ${short(y)}. Not all three.`;
  }
  const calm = () => S.round < raids() ? `Rivals can’t raid before round ${raids()}.` : '';
  const SAGE = {
    // the virtuous city: parts that serve one another
    alfarabi(me, l) {
      for (const a of l) for (const b of l) if (a !== b && b.k === 'army' && a.k !== 'army' && (a.p === b.p || P[a.p].adj.includes(b.p))) return `An army in ${P[b.p].n} would also ${a.p === b.p ? 'guard what you build there' : `stand beside ${P[a.p].n}`}. ${calm()} Do those two help each other enough to go together?`;
      return `Each of these helps you alone. ${calm()} Which one makes your next turn’s move better too?`;
    },
    // order before all: what is the harm if you are wrong?
    alghazali(me, l) {
      const harm = m => m.k === 'attack' ? { n: m.n * 3, t: `the attack costs ${m.n} arm${m.n === 1 ? 'y' : 'ies'} if it fails` } : m.k === 'army' ? { n: m.price, t: `the army is ${m.price} goods wasted if nobody comes` } : { n: m.price, t: `${m.k === 'market' ? 'the market' : `settling ${P[m.p].n}`} is ${m.price} goods lost if a rival takes it` };
      const h = l.map(harm).sort((a, b) => b.n - a.n); return `Suppose you are wrong. ${up(h[0].t)}${h[1] ? `, and ${h[1].t}` : ''}. ${calm()} Which mistake could you live with?`;
    },
    // the physician: find the weakest part first
    ibnsina(me, l) {
      const own = ownList(me).filter(p => hostileAdj(me, p).length).sort((a, b) => threatAt(me, b) - threatAt(me, a))[0], rk = ranking(), gap = rk[0].s.total - rk.find(x => x.i === me).s.total, low = RES.reduce((a, r) => S.f[me].res[r] < S.f[me].res[a] ? r : a, 'F');
      const ill = own !== undefined && threatAt(me, own) >= 1 ? `${P[own].n} is outnumbered` : gap > 2 ? `you are ${gap} points behind` : `you are shortest of ${RN[low]}`; return `Look for the weakest part: ${ill}. ${calm()} Which of these treats that, and can it wait a turn?`;
    },
  };
  const up = s => s[0].toUpperCase() + s.slice(1), tidy = s => s.replace(/ {2,}/g, ' ').trim();
  function weigh(me, sitting, sage) {
    const l = sitting.real.map(r => r.m); if (!l.length) return '';
    if (l.length === 1) return tidy(`There is only one move on the table. ${calm()} Is there something better to save for?`);
    if (l.length>1) return tidy(`${compatibility(me,l).title}. ${SAGE[sage] ? SAGE[sage](me,l) : 'Which constraint matters most this turn?'}`);
    if (sitting.even) return tidy(`Either is fine: they cost and earn about the same. ${afford(me, l)}`);
    return tidy(`${afford(me, l)} ${SAGE[sage] ? SAGE[sage](me, l) : `${calm()} There ${left() === 1 ? 'is 1 round' : `are ${left()} rounds`} after this one. Do you need goods, safety or points most?`}`);
  }
  function reason(me,m,seat) {
    if(seat==='treasurer') return 'Income: about '+Math.round(m.goods*10)/10+' goods before the end.';
    if(seat==='marshal') return m.k==='claim'?'Safety: a peaceful opening on land with no rival border.':m.k==='army'?'Security: '+(m.storm?'build strength beside the crown.':'reduce border exposure.'): 'Battle: '+Math.round(m.pr*100)+'% chance of winning.';
    return m.k==='army'?'Standing: strengthen a possible bid for the '+pt(S.crown.v)+' crown.':m.k==='attack'?'Standing: capture land carrying '+pt(worth(m.p))+' if successful.':'Standing: '+pt(m.k==='market'?1:worth(m.p)+(region(me,m.p).whole?3:0))+(m.k==='claim'&&region(me,m.p).whole?' including a complete region':'')+'.';
  }
  return { reason, SEATS, sit, moves, PICK, does, plain, clear, weigh, same, ten, compatibility };
})();
