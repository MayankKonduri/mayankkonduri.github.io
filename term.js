// The console at the top of the home page. It types the intro, then takes commands.
// build.py puts this file inside index.html.
{
const $ = id => document.getElementById(id), scr = $('scr'), log = $('log');
const form = scr.querySelector('form'), inp = form.querySelector('input');
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const wait = ms => new Promise(r => setTimeout(r, ms));
const past = [];   // commands typed so far

// Typing. The whole text stays in the page (transparent until typed), so nothing moves around.
const typer = el => {
  const s = el.textContent, a = document.createElement('span'), b = document.createElement('span');
  let turn = 0; b.className = 't';
  const show = i => { a.textContent = s.slice(0, i); b.textContent = s.slice(i); };
  return {
    reset() { turn++; el.classList.remove('on'); show(0); el.replaceChildren(a, b); },
    async type(ms, step = 1, stop = () => false) {
      const me = ++turn; el.classList.remove('wait'); el.classList.add('on');
      for (let i = 0; i < s.length && !stop(); i += step) { show(i); await wait(ms); if (me !== turn) return; }
      el.textContent = s; el.classList.remove('on');
    }};
};

// Runs play() when el comes into view and reset() once it is fully out of view, every time.
const watch = (el, part, play, reset) => {
  let fresh = true;
  new IntersectionObserver(hits => {
    const h = hits[hits.length - 1];
    if (!h.isIntersecting) { if (!fresh && reset() !== false) fresh = true; }
    else if (fresh && h.intersectionRatio >= part) { fresh = false; play(); }
  }, {threshold: [0, part]}).observe(el);
};

let ready = true;
form.hidden = false;
if (!calm) {
  const intro = [...scr.querySelectorAll('.cmd,h1,.bio')], type = intro.map(typer);
  let round = 0, skip = false;
  for (const ev of ['keydown', 'pointerdown']) addEventListener(ev, () => skip = true);
  const reset = () => {
    if (past.length || inp.value) return false;   // someone is using the console, so leave it alone
    round++; ready = false; type.forEach(t => t.reset()); [...intro, form].forEach(x => x.classList.add('wait'));
  };
  const play = async () => {
    const me = ++round; skip = false; await wait(300);
    for (const [i, x] of intro.entries()) {
      if (me !== round) return;
      const bio = x.matches('.bio');
      await type[i].type(bio ? 12 : 45, bio ? 4 : 1, () => skip);
      if (!skip) await wait(160);
    }
    if (me !== round) return;
    form.classList.remove('wait'); await wait(400); if (me === round) ready = true;
  };
  reset(); watch(scr, .4, play, reset);

  // Section headings
  addEventListener('DOMContentLoaded', () => document.querySelectorAll('section h2,footer h2').forEach(h => {
    const t = typer(h); t.reset(); watch(h, .9, () => t.type(38), () => t.reset());
  }));
}

// Commands
const say = (...parts) => { const p = document.createElement('p'); p.append(...parts); log.append(p); return p; };
const btn = (text, line = text) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = text; b.onclick = () => run(line); return b; };
const projects = () => [...document.querySelectorAll('#projects article a')].map(a => ({
  a, id: a.getAttribute('href').match(/([a-z-]+)\/?$/)[1], name: a.querySelector('h3').textContent, tag: a.querySelector('strong').textContent}));
const go = id => () => { say(`Going to ${id}.`); inp.blur(); $(id).scrollIntoView(); };
const mail = () => document.querySelector('footer a[href^="mailto:"]').cloneNode();
const email = () => { const m = mail(); m.textContent = m.getAttribute('href').slice(7); return m; };

const HELP = [['projects', 'see what I built'], ['research', 'papers and posters'], ['experience', 'where I have worked'], ['awards', 'a few wins'],
  ['certifications', 'what I am certified in'], ['skills', 'tools I use'], ['resume', 'open my résumé'], ['contact', 'say hello'], ['clear', 'start fresh']];
const CMD = {
  help: () => HELP.forEach(([c, d]) => say(btn(c), d).className = 'row'),
  projects: go('projects'), skills: go('skills'), contact: go('contact'),
  list: () => { projects().forEach(p => say(btn(p.id, 'open ' + p.id), '  ' + p.tag)); say('Click one, or type its name.'); },
  research: go('research'), experience: go('experience'), awards: go('awards'), certifications: go('certifications'),
  resume: () => { const n = document.querySelector('#cvnote .note');
    if (n) say(...n.cloneNode(true).childNodes); else { say('Opening my résumé.'); document.getElementById('cv').click(); } },
  email: () => say('Email me at ', email(), '.'),
  clear: () => { log.replaceChildren(); scr.style.height = ''; past.length = at = 0; },
  whoami: () => say(scr.querySelector('h1').textContent),
  about: () => say(scr.querySelector('.bio').textContent),
  date: () => say(new Date().toLocaleString()),
};
const ALIAS = {ls: 'list', open: 'list', work: 'experience', certs: 'certifications', cv: 'resume', cls: 'clear'};

let at = 0;
const run = line => {
  line = line.trim(); if (!line) return;
  if (!scr.style.height) scr.style.height = scr.offsetHeight + 'px';
  past.push(line); at = past.length;
  say(line).className = 'cmd';
  let w = line.normalize('NFD').toLowerCase().replace(/\.(txt|pdf|md)\b/g, '').replace(/[^a-z0-9\s-]/g, '').trim().split(/\s+/).join(' ');
  w = w.replace(/^(open|cd|cat|ls|go|show) (?=.)/, ''); w = Object.hasOwn(ALIAS, w) ? ALIAS[w] : w;
  const p = projects().find(p => p.id === w.replace(/ /g, '-') || p.name.toLowerCase() === w);
  if (Object.hasOwn(CMD, w)) CMD[w]();
  else if (p) { say(`Opening ${p.name}.`); p.a.click(); }
  else if (w.startsWith('hook')) say("Hook 'em, Horns!");
  else if (w.startsWith('sudo')) say('Permission granted. Email me at ', email(), '.');
  else say(`I don't know "${line.slice(0, 40)}". Try `, btn('help'), '.');
  scr.scrollTop = scr.scrollHeight;
};
form.onsubmit = ev => { ev.preventDefault(); run(inp.value); inp.value = ''; };
inp.onkeydown = ev => {
  if (ev.key !== 'ArrowUp' && ev.key !== 'ArrowDown') return;
  ev.preventDefault(); at = Math.max(0, Math.min(past.length, at + (ev.key === 'ArrowUp' ? -1 : 1))); inp.value = past[at] || '';
};
scr.onclick = ev => { if (ready && !ev.target.closest('a,button') && !String(getSelection())) inp.focus({preventScroll: true}); };
}
