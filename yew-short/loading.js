// The loading screen: where this is, and one thing that is on record about it.
import { HERE } from './data/index.js';

const $ = id => document.getElementById(id), wave = HERE.waves[Math.floor(Math.random() * HERE.waves.length)];
document.title = `Yew • ${HERE.name}`;
document.body.dataset.battle = HERE.id;
const h = document.querySelector('#load h1, #loading')?.parentElement?.querySelector('h1'); if (h) h.textContent = HERE.name;
$('load-art')?.remove();
$('fact-text').textContent = wave.history; $('fact-source').textContent = ''; $('fact').hidden = false;
