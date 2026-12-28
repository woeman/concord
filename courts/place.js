// One court in its real place, shown by Agora's own film.js: a picture made in Blender (courts/build) from Agora's own camera, over
// a low relief of its depth. If our picture can't be reached, Agora's own room opens instead, so a match never waits on it.
import { filmSet } from '../../Agora/bestiary/js/saga/film.js';
import { lift } from './lift.js';
const here = new URL('./', import.meta.url).href;

export function place(set, own) {
  const ours = filmSet(set); let use = ours;
  return {
    async prepare(from) {
      try { return await ours.prepare(here); }
      catch (e) {
        console.warn('Concord: ' + set.name + ' could not be opened, so Agora’s own room is used.', e);
        use = await import(new URL(`../../Agora/bestiary/js/saga/${own}?own`, import.meta.url)); // the added word keeps the import map from sending us back here
        return use.prepare(from);
      }
    },
    cameraPose: lift(C => use.cameraPose(C)),
    makeArena: (...a) => use.makeArena(...a),
  };
}
