// Weave the cloth as the reader scrolls and mark the current date on the rail.
const woven = document.querySelector('.woven'), eras = document.querySelector('.eras'), rail = document.querySelector('.rail');
const links = [...rail.children], stops = links.map(a => document.querySelector(a.hash));
let current = -1, queued = false;
function update() {
  queued = false;
  const box = eras.getBoundingClientRect(), view = innerHeight;
  woven.style.setProperty('--p', Math.max(6, Math.min(100, -box.top / (box.height - view) * 100)));
  const now = stops.findLastIndex(s => s.getBoundingClientRect().top < view * .5);
  if (now === current) return;
  links[current]?.removeAttribute('aria-current');
  current = now;
  const a = links[now];
  if (!a) return;
  a.setAttribute('aria-current', 'step');
  rail.scrollTo({ left: a.offsetLeft - (rail.clientWidth - a.clientWidth) / 2 });
}
const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
addEventListener('scroll', queue, { passive: true });
addEventListener('resize', queue);
update();
