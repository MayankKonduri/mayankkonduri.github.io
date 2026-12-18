// The picture slideshow on project pages. build.py puts this file inside each project page.
// Under the pictures is one bar segment per picture: click a segment to jump to that picture.
// Without JavaScript the pictures simply stack, one under another.
{
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const TIME = 5000;   // how long each picture stays, in milliseconds (keep equal to the 5s in styles.css)

for (const box of document.querySelectorAll('.show:not([data-on])')) {
  box.dataset.on = '1';
  box.classList.add('js');
  const S = [...box.querySelectorAll('.slide')], seg = [...box.querySelectorAll('.ctl button')], n = S.length;
  let i = 0, timer = 0, left = TIME, start = 0, playing = false, seen = false, held = false;

  // Start or pause the clock, keeping the time already spent on this picture.
  const sync = () => {
    const run = !calm && seen && !held && !document.hidden;
    if (run && !playing) { playing = true; start = performance.now(); timer = setTimeout(() => go(i + 1), left); }
    if (!run && playing) { playing = false; clearTimeout(timer); left = Math.max(0, left - (performance.now() - start)); }
    box.classList.toggle('held', !run);
  };
  const go = k => {
    S[i].classList.remove('on'); S[i].setAttribute('aria-hidden', 'true');
    i = (k + n) % n;
    S[i].classList.add('on'); S[i].removeAttribute('aria-hidden');
    seg.forEach((b, j) => {
      b.classList.toggle('done', j < i); b.classList.toggle('cur', j === i); b.classList.remove('run');
      if (j === i) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
    });
    if (!calm) { void seg[i].offsetWidth; seg[i].classList.add('run'); }
    clearTimeout(timer); playing = false; left = TIME; sync();
  };

  S.forEach((s, k) => { if (k) s.setAttribute('aria-hidden', 'true'); });
  S[0].classList.add('on');
  seg.forEach((b, k) => { b.onclick = () => go(k); });
  go(0);

  box.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') { e.preventDefault(); go(i - 1); seg[i].focus(); }
    if (e.key === 'ArrowRight') { e.preventDefault(); go(i + 1); seg[i].focus(); }
  });

  // Hold still while someone points at it or tabs into it.
  box.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { held = true; sync(); } });
  box.addEventListener('pointerleave', () => { held = false; sync(); });
  box.addEventListener('focusin', () => { held = true; sync(); });
  box.addEventListener('focusout', e => { if (!box.contains(e.relatedTarget)) { held = false; sync(); } });

  // Swipe on phones.
  const frame = box.querySelector('.slides');
  let x0 = null;
  frame.addEventListener('pointerdown', e => { x0 = e.clientX; });
  frame.addEventListener('pointercancel', () => { x0 = null; });
  frame.addEventListener('pointerup', e => {
    if (x0 === null) return;
    const dx = e.clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) go(dx < 0 ? i + 1 : i - 1);
  });

  // Only move while the slideshow is on screen.
  new IntersectionObserver(h => { seen = h[h.length - 1].isIntersecting; sync(); }, {threshold: .3}).observe(frame);
  document.addEventListener('visibilitychange', sync);
}
}
