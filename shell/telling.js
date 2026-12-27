// What happened, told back on the last page: at most three short sentences, made from the letters the games sent each other.
// The things that crossed are the ones worth telling, because they are the easiest to miss while you play.
const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a.at(-1), once = a => [...new Set(a)], some = (a, n = 3) => a.length > n ? [...a.slice(0, n - 1), `${a.length - n + 1} more`] : a;
export function telling(C, games) {
  const v = games.includes('vassalia') ? C.letters('vassalia') : [], a = games.includes('agora') ? C.letters('agora') : [], y = games.includes('yew') ? C.letters('yew') : [], out = [];
  const of = (all, t) => all.filter(e => e.type === t), places = t => once(of(v, t).map(e => e.place));
  // the land: what was fought over matters more than what was settled
  const took = places('stormed'), fell = places('fell'), both = took.filter(p => fell.includes(p)), map = C.standing('vassalia')?.map;
  if (both.length) { const p = both.at(-1), last = v.filter(e => e.place === p && (e.type === 'stormed' || e.type === 'fell')).at(-1); out.push(last.type === 'fell' ? `${p} was yours for a while.` : `You lost ${p}, and took it back.`); }
  else if (took.length) out.push(`You took ${list(some(took))}.`);
  else if (fell.length) out.push(`${list(some(fell))} fell.`);
  // what one game did for the other
  const guest = of(a, 'guest')[0], first = of(a, 'fallen')[0];
  if (fell.length && a.length) out.push(`The people of ${fell[0]} came to the court by boat.`);
  else if (guest && v.length) out.push(`${guest.name} sat in both councils.`);
  // the water
  const wet = once(of(a, 'tide').flatMap(e => C.TIDES?.[map]?.[e.stage] || []));
  if (wet.length && v.length) out.push(`The water took ${list(some(wet, 4))}, and gave ${wet.length > 1 ? 'them' : 'it'} back.`);
  else if (first) out.push(`${first.name} was the first to leave the court.`);
  const held = of(y, 'held').length; if (held && out.length < 3) out.push(`The line held ${held} wave${held === 1 ? '' : 's'}.`);
  return out.slice(0, 3);
}
