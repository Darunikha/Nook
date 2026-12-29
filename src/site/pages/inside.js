import { art, esc } from '../lib.js';
import { cafeBySlug } from '../data/cafes.js';
import { INTERIORS } from '../data/interiors.js';
import { mySeat, takeSeat, noteVisit } from '../data/seat.js';

/* Inside a café: #/cafe/<slug>/inside. The page stays still while the room moves behind it.
   The room is drawn by interiors/room.js; which room, and its moods, come from data/interiors.js. */
const icon = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
const SUN = 'M12 8a4 4 0 1 0 .1 0M12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 17.300l1.400 1.400M18.700 5.300l-1.400 1.400M6.700 17.300l-1.400 1.400', LAMP = 'M8 4h8l3 9H5zM12 13v6M8 20.500h8', BACK = 'M14.500 5.500C11.500 8 9.500 10 8 12c1.500 2 3.500 4 6.500 6.500';

export function insideView(slug) {
  const c = cafeBySlug(slug), { door } = INTERIORS[slug];
  return `<section class="indoors" data-state="outside" aria-label="Inside ${esc(c.name)}">
    <canvas tabindex="0" role="img" aria-label="The inside of ${esc(c.name)}, painted in watercolour. Drag or use the arrow keys to look around, plus and minus to look closer."></canvas>
    <div class="tags"></div>
    <div class="threshold" style="--dx:${door[0] * 100}%;--dy:${door[1] * 100}%"><div class="front">${art(c.art.name, { alt: c.art.alt, ratio: c.art.ratio, eager: true, sizes: '(max-width: 760px) 92vw, 620px' })}</div><p class="opening" role="status"><span>Opening the door…</span><i><b></b></i></p></div>
    <header><a class="leave" href="#/explore/on-the-map/${c.slug}">${icon(BACK)}<span>Back to Explore</span></a><div class="sign"><h1>${esc(c.name)}</h1><p>${esc(c.city)}, ${esc(c.country)}</p></div><button type="button" class="air" hidden></button></header>
    <div class="corner" hidden></div>
    <p class="hint" hidden>Drag to look around</p>
  </section>`;
}

export function mountInside(main, slug) {
  const c = cafeBySlug(slug), cfg = INTERIORS[slug], root = main.querySelector('.indoors'), $ = (s) => root.querySelector(s), canvas = $('canvas'), tags = $('.tags'), corner = $('.corner'), mood = $('.air'), hint = $('.hint');
  const stop = new AbortController(), on = (el, type, fn, o) => el.addEventListener(type, fn, { signal: stop.signal, ...o }), still = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = (ms) => new Promise((r) => setTimeout(r, ms));
  let room = null, gone = false, light = 0, chosen = null, busy = true, trip = 0;
  document.documentElement.classList.add('is-indoors');

  const seatButton = (s) => { const mine = mySeat(slug)?.seat === s.id; return `<li><button type="button" data-seat="${s.id}"><b>${esc(s.name)}</b><small>${mine ? 'Your corner' : esc(s.kind)}</small></button></li>`; };
  function choices() {
    corner.hidden = false; corner.className = 'corner choices';
    corner.innerHTML = `<h2>Find your corner</h2><ul>${room.seats.map(seatButton).join('')}</ul>`;
  }
  function consider(s) {
    corner.hidden = false; corner.className = 'corner card';
    corner.innerHTML = `<p class="kind">${esc(s.kind)}</p><h2>${esc(s.name)}</h2><p>${esc(s.note)}</p><div class="doors"><button type="button" class="button" data-take>Sit here</button><button type="button" class="button quiet" data-stand>Keep looking</button></div>`;
  }
  function settled(s) {
    corner.className = 'corner card ready';
    corner.innerHTML = `<h2 role="status" tabindex="-1">Your little corner is ready.</h2><p>${esc(s.name)}, ${esc(c.name)}. Nook will keep it for you.</p><div class="doors"><a class="button" href="study.html">Enter the Study Space</a><button type="button" class="button quiet" data-stand>Change seat</button></div>`;
    corner.querySelector('h2').focus({ preventScroll: true });
  }
  function drawTags() {
    tags.innerHTML = room.seats.map((s) => `<button type="button" class="tag" data-seat="${s.id}" tabindex="-1" aria-hidden="true"><span>${esc(s.name)}</span></button>`).join('');
  }
  function placeTags() {
    if (!room) return;
    const els = tags.children, w = root.clientWidth, h = root.clientHeight, taken = [];
    // the nearest seats speak first; a tag that would lie on another one waits
    const spots = room.seats.map((s, i) => ({ s, el: els[i], p: room.place(s.spot) })).sort((a, b) => (a.p?.far ?? 99) - (b.p?.far ?? 99));
    for (const { s, el, p } of spots) {
      if (!el) continue;
      let show = p && !busy && s !== chosen && p.far > 1 && p.x > 70 && p.x < w - 70 && p.y > 110 && p.y < h - 110;
      if (show && taken.some((q) => Math.abs(q.x - p.x) < 170 && Math.abs(q.y - p.y) < 44)) show = false;
      if (show) taken.push(p);
      el.classList.toggle('on', Boolean(show));
      if (p) { el.style.transform = `translate(${p.x.toFixed(1)}px, ${p.y.toFixed(1)}px)`; el.style.setProperty('--far', Math.max(.78, Math.min(1.05, 1.25 - p.far * .06)).toFixed(3)); }
    }
  }
  async function choose(id) {
    const s = room.seats.find((q) => q.id === id); if (!s || s === chosen) return;
    const t = ++trip; chosen = s; root.dataset.state = 'seat'; hint.hidden = true; consider(s); room.highlight(s.n);
    corner.querySelector('[data-take]').focus({ preventScroll: true }); await room.sit(s);
    // the wash fades a little once you are there, so it does not sit in front of your eyes
    if (t === trip && !gone) setTimeout(() => { if (t === trip && !gone && chosen === s) room.highlight(0); }, 1600);
  }
  async function stand() { ++trip; const was = chosen; chosen = null; root.dataset.state = 'looking'; room.highlight(0); choices(); corner.querySelector(`[data-seat="${was?.id}"]`)?.focus({ preventScroll: true }); await room.arrive(); }
  function setLight(i, now) {
    light = i; const m = cfg.light[i], next = cfg.light[(i + 1) % cfg.light.length]; room.light(m.evening, now); root.classList.toggle('dusk', m.evening > .6);
    mood.hidden = false; mood.innerHTML = `${icon(m.evening > .6 ? LAMP : SUN)}<span>${esc(m.name)}</span>`; mood.setAttribute('aria-label', `${m.name}. Change to ${next.name.toLowerCase()}`); mood.title = `Change to ${next.name.toLowerCase()}`;
  }
  function sorry() {
    if (gone) return; busy = true; room?.close(); room = null; root.dataset.state = 'shut'; tags.innerHTML = ''; mood.hidden = hint.hidden = true;
    corner.hidden = false; corner.className = 'corner card'; corner.innerHTML = `<h2 role="status">The door is stuck.</h2><p>This café couldn’t be opened just now. You can try the door again, or work in the Study Space instead.</p><div class="doors"><button type="button" class="button" data-again>Try again</button><a class="button quiet" href="study.html">Open the Study Space</a></div>`;
  }

  async function open() {
    busy = true; root.dataset.state = 'outside'; corner.hidden = true;
    const bar = $('.opening b'), t0 = performance.now(); bar.style.scale = '0 1';
    try {
      const { openRoom } = await import('../interiors/room.js'); if (gone) return;
      const r = await openRoom(canvas, cfg, { still, signal: stop.signal, onProgress: (p) => { bar.style.scale = `${p} 1`; }, onMove: placeTags, onLost: sorry });
      if (gone) { r.close(); return; }
      room = r;
    } catch (e) { if (!gone) { console.warn('Nook could not open this café', e); sorry(); } return; }
    drawTags(); setLight(0, true); room.lean(0, 0);
    await wait(Math.max(0, (still ? 0 : 1100) - (performance.now() - t0))); if (gone) return; // long enough to see where you are
    root.dataset.state = 'entering'; if (!still) await wait(1050); if (gone) return;       // up to the door
    root.dataset.state = 'looking'; noteVisit(slug); await room.enter(); if (gone) return;
    busy = false; choices(); hint.hidden = false; setTimeout(() => { hint.hidden = true; }, 6000); placeTags(); room.light(cfg.light[light].evening);
  }

  // ---- hands
  const fingers = new Map(); let start = null, spread = 0;
  const at = (e) => { const b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; };
  on(canvas, 'pointerdown', (e) => { if (!room || busy) return; canvas.setPointerCapture(e.pointerId); fingers.set(e.pointerId, at(e)); start = fingers.size === 1 ? at(e) : null; spread = 0; root.classList.add('turning'); });
  on(canvas, 'pointermove', (e) => {
    if (!room || busy) return; const p = at(e), was = fingers.get(e.pointerId);
    if (!was) { if (e.pointerType === 'mouse') { room.lean(p[0] / canvas.clientWidth * 2 - 1, p[1] / canvas.clientHeight * 2 - 1); const s = room.seatAt(...p); canvas.classList.toggle('over', Boolean(s && s !== chosen)); if (!chosen) room.highlight(s ? s.n : 0); } return; }
    fingers.set(e.pointerId, p);
    if (fingers.size === 2) { const [a, b] = [...fingers.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (spread) room.zoom(spread / d); spread = d; return; }
    room.look(p[0] - was[0], p[1] - was[1]); if (start && Math.hypot(p[0] - start[0], p[1] - start[1]) > 6) { start = null; hint.hidden = true; }
  });
  const up = (e) => { if (!fingers.delete(e.pointerId)) return; spread = 0; if (!fingers.size) root.classList.remove('turning'); if (e.type === 'pointerup' && start && room && !busy) { const s = room.seatAt(...at(e)); if (s) choose(s.id); } start = null; };
  on(canvas, 'pointerup', up); on(canvas, 'pointercancel', up);
  on(canvas, 'pointerleave', () => { if (room && !busy) { room.lean(0, 0); if (!chosen) room.highlight(0); } });
  on(canvas, 'wheel', (e) => { e.preventDefault(); if (room && !busy) room.zoom(Math.exp(clampWheel(e) * .0012)); }, { passive: false });
  on(root, 'keydown', (e) => {
    if (!room || busy) return;
    if (e.key === 'Escape' && chosen) { stand(); return; }
    if (e.target !== canvas) return; const k = { ArrowLeft: [70, 0], ArrowRight: [-70, 0], ArrowUp: [0, 50], ArrowDown: [0, -50] }[e.key];
    if (k) { e.preventDefault(); room.look(...k); } else if (e.key === '+' || e.key === '=') room.zoom(.88); else if (e.key === '-') room.zoom(1.14);
  });
  on(root, 'click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.matches('[data-again]')) { open(); return; }
    if (!room || busy) return;
    if (b.dataset.seat) choose(b.dataset.seat); else if (b === mood) setLight((light + 1) % cfg.light.length); else if (b.matches('[data-stand]')) stand();
    else if (b.matches('[data-take]') && chosen) { takeSeat(slug, chosen); settled(chosen); }
  });
  for (const [type, lit] of [['pointerover', true], ['focusin', true], ['pointerout', false], ['focusout', false]]) on(root, type, (e) => { const b = e.target.closest?.('[data-seat]'); if (b && room && !busy && !chosen) room.highlight(lit ? room.seats.find((s) => s.id === b.dataset.seat).n : 0); });
  open();
  return () => { gone = true; stop.abort(); document.documentElement.classList.remove('is-indoors'); room?.close(); room = null; };
}
const clampWheel = (e) => Math.max(-120, Math.min(120, e.deltaY * (e.deltaMode ? 30 : 1)));
