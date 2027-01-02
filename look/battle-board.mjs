// Concord linked game only. Distinct, reviewed presentation layers.
import { Board as DuelBoard } from '../duels/board.mjs?v=secondarywing2';
import { withGrounding } from '../grounding/layer.mjs';
export * from '../duels/board.mjs?v=secondarywing2';
export const Board=withGrounding(DuelBoard);
