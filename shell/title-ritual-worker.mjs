// Prepares deterministic audio samples off the UI thread. Does not open an
// AudioContext or play sound; only a later trusted title gesture may do so.
import { ritualSamples } from './title-ritual.mjs';
try {
  const score=ritualSamples();
  postMessage({score},Object.values(score.parts).flatMap(channels=>channels.map(a=>a.buffer)));
} catch(error) { postMessage({error:String(error?.message||error)}) }
