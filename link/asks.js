// The question, one for each place. The words are the story's (story/matches.json). What each answer does is here, in parts
// that link/vassalia.js knows how to do:
//   now {army, part, sight}   at once          each {F}     goods every turn, up or down      trail   the scarcest good each turn you are not leading
//   flood {F, army}           with every flood  floor        the lamp never goes low           bright  the lamp stays bright
//   skip                      the next lamp's good is not paid                                keys    key lands count at the end, held or lost
//   bet                       1 more point at the end if you win at court, 1 less if you do not
//   lost                      whatever you lose sends an item part with its people
window.CONCORD.ASKS = {
  1: { who: 'The Under-Scribe asks', q: 'The water is at the door. What do you carry out first?', a: [
    ['grain', 'The grain', 'Each flood leaves you 2 more Food.', { flood: { F: 2 } }],
    ['tablets', 'The tablets', 'Your council always sees at least clearly.', { floor: 1 }],
    ['people', 'The people', 'Each flood sends you 1 army.', { flood: { army: 1 } }]] },
  2: { who: 'After an old bargain with gods', q: 'The river offers to stop. What will you owe it?', a: [
    ['harvest', 'A harvest', '3 Food now. 1 Food less every turn after.', { now: { F: 3 }, each: { F: -1 } }],
    ['name', 'My name on the wall', '1 more point if you win at court. 1 less if you do not.', { bet: 1 }],
    ['nothing', 'Nothing. Let it come', 'Every flood leaves you 1 more Food.', { flood: { F: 1 } }]] },
  3: { who: 'After Diogenes, who wanted nothing', q: 'You may keep one thing from the tomb. Do you?', a: [
    ['take', 'Take it', 'An item part now. Your next good from the court is lost.', { now: { part: 1 }, skip: 1 }],
    ['leave', 'Leave it', '1 Gold every turn.', { each: { G: 1 } }],
    ['read', 'Read the warning again', 'Your lamp stays bright.', { bright: 1 }]] },
  4: { who: 'After Hammurabi’s laws and Al-Farabi’s virtuous city', q: 'The stone is gone. What is the law now?', a: [
    ['same', 'What it always said', 'Your lamp never goes low.', { floor: 1 }],
    ['vote', 'Whatever we agree on', 'Your scarcest good each turn, while you are not in the lead.', { trail: 1 }],
    ['mine', 'Whatever I can hold', '1 army now. Key lands count for 1 more at the end, or 1 less if you lose them.', { now: { army: 1 }, keys: 1 }]] },
  5: { who: 'After Al-Farabi', q: 'The wall is not finished. Who do you let in before it shuts?', a: [
    ['all', 'Everyone', '2 armies now. 1 Food less every turn.', { now: { army: 2 }, each: { F: -1 } }],
    ['useful', 'Those who can build', '1 Materials every turn.', { each: { M: 1 } }],
    ['own', 'Our own', '1 army now. Your next good from the court is lost.', { now: { army: 1 }, skip: 1 }]] },
  6: { who: 'After Ibn Sina’s floating man', q: 'Take away your land, your army and your name. Is anything left that is still you?', a: [
    ['yes', 'Yes. I am', 'Whatever you lose sends an item part to the court.', { lost: 1 }],
    ['no', 'No. I am what I hold', 'Each key land you hold at the end is 1 more point. Each one you lose is 1 less.', { keys: 1 }],
    ['later', 'Ask me when it’s gone', 'Your lamp stays bright. Your next good from the court is lost.', { bright: 1, skip: 1 }]] },
  7: { who: 'The Under-Scribe asks', q: 'One gate is open. Who receives the water first?', a: [
    ['share', 'Both gardens', 'Every flood leaves you 2 more Food.', { flood: { F: 2 } }],
    ['reserve', 'Keep some for the dry season', 'Your scarcest good each turn, while you are not in the lead.', { trail: 1 }],
    ['repair', 'Repair the gates', 'Your lamp never goes low.', { floor: 1 }]] },
  8: { who: 'The Under-Scribe asks', q: 'The road runs through your land. What do travellers owe you?', a: [
    ['toll', 'A toll', '1 Gold every turn.', { each: { G: 1 } }],
    ['nothing', 'Nothing. Let them pass', 'Your scarcest good each turn, while you are not in the lead.', { trail: 1 }],
    ['cistern', 'An hour’s digging', 'The new cisterns fill. Every flood leaves you 2 more Food.', { flood: { F: 2 } }]] },
  9: { who: 'The Under-Scribe asks', q: 'One spring, and an army outside. Who drinks first?', a: [
    ['wall', 'Whoever is on the wall', '2 armies now. 1 Food less every turn.', { now: { army: 2 }, each: { F: -1 } }],
    ['all', 'Everyone, the same cup', 'Your lamp never goes low.', { floor: 1 }],
    ['camels', 'The camels. We will need them', '1 Gold every turn.', { each: { G: 1 } }]] },
  10: { who: 'The Under-Scribe asks', q: 'Somebody is digging towards you in the dark. What do you do?', a: [
    ['knock', 'Knock, and listen', 'Your lamp stays bright.', { bright: 1 }],
    ['dig', 'Keep digging', '1 Materials every turn.', { each: { M: 1 } }],
    ['guard', 'Post a guard', '1 army now. Key lands count for 1 more at the end, or 1 less if you lose them.', { now: { army: 1 }, keys: 1 }]] },
};

// The lands that go under, by map and by the stage Agora has reached. Names are the game's own.
window.CONCORD.TIDES = {
  irq: { 2: ['Basra'], 3: ['Dhi Qar', 'Maysan'], 4: ['Wasit'] },
  tur: { 2: ['Batman'], 3: ['Şırnak', 'Siirt'] },
  tig: { 2: ['Batman'], 3: ['Şırnak', 'Siirt'] },
  ahw: { 2: ['Al-Faw'], 3: ['Basra', 'Abu al-Khasib'], 4: ['Al-Qurnah'] },
  irn: { 2: ['Bushehr'], 3: ['Khuzestan', 'Hormozgan'] },
  bab: { 2: ['Kut'], 3: ['Diwaniyah', 'Numaniyah'], 4: ['Isin'] },
  sau: { 2: ['Jeddah'], 3: ['Yanbu', 'Al Qunfudhah'] },
  // Invented tide events in the low coast and gardens, not a map of historical flooding.
  yem: { 2: ['Aden'], 3: ['Qana', 'Muza'], 4: ['Abyan Garden'] },
  // The same: the salt sea and the Jordan, the Syrian coast and the Euphrates, the sea road and the Jordan.
  jor: { 2: ['Zoar'], 3: ['Ezion-Geber', 'Succoth'], 4: ['Pella'] },
  syr: { 2: ['Antarados'], 3: ['Circesium', 'Balikh'], 4: ['Nicephorium'] },
  isr: { 2: ['Dor'], 3: ['Sharon', 'Yarkon'], 4: ['Jordan Valley'] },
};
