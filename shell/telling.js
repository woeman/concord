// What happened, told back on the last page: at most three short sentences, made from the letters the games sent each other and
// from how each of them stood at the end. What decided the match comes first: a win that hung on the court, a crown, or a few
// points of health is the thing worth remembering, and it is easy to miss with two games in play. Then the land, then what crossed.
const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a.at(-1), once = a => [...new Set(a)], some = (a, n = 3) => a.length > n ? [...a.slice(0, n - 1), `${a.length - n + 1} more`] : a;
const many = (n, one) => `${n} ${one}${n === 1 ? '' : 's'}`, up = s => s.replace(/^./, c => c.toUpperCase());

// how the land was decided, when it was close enough to say
function land(v, court, wall) {
  if (!v?.over || !v.all?.length) return '';
  const top = Math.max(...v.all.filter(x => !x[1]).map(x => x[0]), 0), extra = v.renown || 0, alone = v.score - extra - top, by = v.score - top, from = court && !wall ? 'The court' : wall && !court ? 'The wall' : 'The other games';
  if (v.over.won && extra && alone <= 0) return `${alone ? `On the land alone you were ${many(-alone, 'point')} behind.` : `The land alone finished level, on ${top}.`} ${from} ${by ? 'won it for you' : 'drew you level, and you held more ground'}.`;
  if (v.over.won && v.crown && v.crownWorth && by < v.crownWorth) return `The crown at ${v.crownAt} decided it.`;
  if (!v.over.won && !v.crown && v.crownOf && -by <= v.crownWorth) return `${up(v.crownOf)} held the crown at ${v.crownAt}, and it decided the land.`;
  if (!v.over.won && by >= -2) return by ? `You were ${many(-by, 'point')} short.` : `The land finished level, on ${top}, and they held more ground.`;
  return v.crown && v.crownAt ? `You finished with the crown, at ${v.crownAt}.` : '';
}
// how the court was decided, when it was close enough to say
function bench(a) {
  if (!a?.over) return '';
  if (a.over.won) return a.low <= 15 ? `You won at court with ${a.hp} health left${a.hp > a.low ? `, after falling to ${a.low}` : ''}.` : '';
  return a.over.place === 2 && a.foe?.hp > 0 && a.foe.hp <= 15 ? `${up(a.foe.name)} won the last fight at court with only ${a.foe.hp} health left.` : '';
}

// match 6 only: how the first match came back
function again(v) {
  const o = v?.over && v.you; if (!o?.known) return '';
  const kept = o.lost.filter(g => !o.back.includes(g));
  if (o.back.length) return `The first time you let ${list(o.lost)} go. This time you took ${kept.length ? list(o.back) : o.lost.length > 1 ? o.lost.length > 2 ? 'them all' : 'both' : 'it'} back.`;
  return o.place === 1 ? 'The Other You held the most land. They never let go of anything.' : o.lost.length ? `You let ${list(o.lost)} go again. The Other You looked after ${o.lost.length > 1 ? 'them' : 'it'}.` : '';
}

// The rivals both games share (link/cast.js), one line each: how they ended on the land, and at the table.
export function rivals(C) {
  const c = C.cast?.(), v = C.standing('vassalia'), a = C.standing('agora'); if (!c || !a?.rivals?.length) return [];
  const nth = n => ['first', 'second', 'third', 'last'][n - 1] || 'last';
  return [...c.land, c.table].map(id => {
    const l = v?.rivals?.find(x => x.id === id), t = a.rivals.find(x => x.id === id), x = C.CAST[id];
    return { id, name: x.name, col: x.col, text: [!l ? 'No land' : l.alive ? `${up(nth(l.place))} on the land, ${many(l.score, 'point')}` : 'Lost all their land', !t ? '' : t.out ? `${nth(a.rivals.length + 2 - t.out)} out at court` : `${t.hp} health left at court`].filter(Boolean).join('. ').replace(/\. (\w)/, (m, w) => '. ' + w.toUpperCase()) };
  });
}

export function telling(C, games) {
  const v = games.includes('vassalia') ? C.letters('vassalia') : [], a = games.includes('agora') ? C.letters('agora') : [], y = games.includes('yew') ? C.letters('yew') : [], out = [];
  const of = (all, t) => all.filter(e => e.type === t), places = t => once(of(v, t).map(e => e.place)), stood = g => games.includes(g) ? C.standing(g) : null;
  out.push(land(stood('vassalia'), a.length, y.length), bench(stood('agora')));
  out.push(again(stood('vassalia')));
  // the land: what was fought over matters more than what was settled
  const took = places('stormed'), fell = places('fell'), both = took.filter(p => fell.includes(p)), map = C.standing('vassalia')?.map;
  if (both.length) { // the place that changed hands most
    const turns = p => v.filter(e => e.place === p && (e.type === 'stormed' || e.type === 'fell')), p = both.reduce((m, q) => turns(q).length >= turns(m).length ? q : m), t = turns(p), n = t.length;
    out.push(n > 2 ? `${p} changed hands ${n} times. It ended ${t.at(-1).type === 'fell' ? 'theirs' : 'yours'}.` : t.at(-1).type === 'fell' ? `${p} was yours for a while.` : `You lost ${p}, and took it back.`);
  } else if (took.length) out.push(`You took ${list(some(took))}.`);
  else if (fell.length) out.push(`${list(some(fell))} fell.`);
  // what one game did for the other
  const guest = of(a, 'guest')[0], first = of(a, 'fallen')[0];
  if (fell.length && a.length) out.push(`The people of ${fell[0]} came to the court by boat.`);
  else if (guest && v.length) out.push(`${guest.name} sat in both councils.`);
  // the water
  const wet = once(of(a, 'tide').flatMap(e => C.TIDES?.[map]?.[e.stage] || []));
  if (wet.length && v.length) out.push(`The water took ${list(some(wet, 4))}, and gave ${wet.length > 1 ? 'them' : 'it'} back.`);
  else if (first) out.push(`${up(first.name)} left the court first.`);
  const held = of(y, 'held').length; if (held && out.filter(Boolean).length < 3) out.push(`The line held ${held} wave${held === 1 ? '' : 's'}.`);
  return out.filter(Boolean).slice(0, 3);
}
