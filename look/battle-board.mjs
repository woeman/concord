// Concord linked game only. Distinct, reviewed presentation layers.
import { Board as DuelBoard } from '../duels/board.mjs';
import { withGrounding } from '../grounding/layer.mjs';
export * from '../duels/board.mjs';
export const Board=withGrounding(DuelBoard);
