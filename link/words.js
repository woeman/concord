// The plainest words in Concord, all in one place: what each game asks of you, and what each philosopher gives. Used by the
// scenes at the start of a match (guide/goals/goals.js), the ribbon over each window (shell/ribbon.js), the lamps on the first
// page and the philosophers' cards in Agora (link/agora.js). Change a word here and it changes everywhere.
window.CONCORD_PLAIN = {
  goals: {
    vassalia: { verb: 'Take', what: 'the land', line: 'Have the most points when the rounds run out.' },
    agora: { verb: 'Outlast', what: 'the court', line: 'Be the last keeper standing.' },
    yew: { verb: 'Hold', what: 'the wall', line: 'Don’t let the line break.', live: 'This one runs in real time. The others wait for you.', short: 'in real time' },
  },
  waits: 'Waiting', cross: 'What happens in one changes the others.', two: 'What happens in one changes the other.',
  near: { 1: 'Maysan', 2: 'Mardin', 3: 'Tayma', 4: 'Ilam', 5: 'Kish', 6: 'Nasiriyah', 7: 'Abyan Garden', 8: 'Madaba', 9: 'Danaba', 10: 'Jezreel' }, // a province close to your seat, for the example that crosses
  // word: true of what they do in Agora (modes/js/agora/rules.js). kind: the creatures that earn the larger gift. film: guide/goals/<film>.webm
  sages: {
    alfarabi: { word: 'Faster', line: 'Your creatures use their powers sooner.', kind: 'trickster', many: 'Tricksters', film: 'faster' },
    alghazali: { word: 'Elusive', line: 'Some blows never land.', kind: 'deathless', many: 'Deathless', film: 'untouched' },
    ibnsina: { word: 'Shielded', line: 'Everyone starts each fight protected.', kind: 'guardian', many: 'Guardians', film: 'shielded' },
  },
};
