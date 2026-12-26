// The loading screen: a painting of the gate and one thing that is on record about it.
import { FACTS } from './data/facts.js';

const $ = id => document.getElementById(id), fact = FACTS[Math.floor(Math.random() * FACTS.length)], img = $('load-art');
img.onload = () => img.classList.add('on');
img.alt = 'Lamps burning before the half-built Ishtar Gate, with the sea beyond the wall';
img.src = window.GATE_HERE + 'art/loading.webp';
$('fact-text').textContent = fact.text; $('fact-source').textContent = fact.source; $('fact').hidden = false;
