// The film before the battle, in the form of Yew's data/openings.js: where the eye goes, and one line for each shot.
export const FILM = {
  cast: [
    { type: 'coutilier', at: [0, -142], n: 24, cols: 5, walk: 1.5 }, { type: 'footMaa', at: [0, -156], n: 24, cols: 6, walk: 1.3, banners: 1 },
    { type: 'crossbow', at: [-15, -138], n: 10, cols: 5, walk: 1.2 }, { type: 'torch', at: [16, -138], n: 10, cols: 5, walk: 1.2 },
  ],
  shots: [
    { sec: 5.4, say: 'Babylon, about 575 BC. The king is building a gate for Ishtar.',
      path: [[30, 34, -128, -14, 20, 60], [20, 27, -112, -30, 24, 120], [8, 21, -92, -44, 30, 200]] },
    { sec: 5, say: 'It is not finished. There is still a hole in the wall, and the sea has found it.',
      path: [[-34, 5, -84, 2, 7, -158], [-22, 4, -96, 1, 8, -160], [-10, 3.2, -108, 0, 8, -162]] },
    { sec: 4.6, say: 'It has made men out of river clay, and it is sending them through.',
      path: [[13, 1.7, -119, -2, 3.4, -146], [8, 1.7, -121, -1, 3.2, -146], [3, 1.9, -124, 0, 3, -146]] },
    { sec: 6, say: 'They want the kiln. Without it there are no blue bricks, and no gate.',
      path: [[-19, 4.6, 33, 0, 2.6, 14], [-13, 5.4, 38, 2, 3, 0], [5, 8, 44, 0, 4, -40]] },
  ],
};
