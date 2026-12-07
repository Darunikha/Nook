// Nook study journal. Saved data keeps the same keys and shapes as earlier versions of the app.
const $ = (id) => document.getElementById(id);
const store = {
  get(key, fallback) { try { return JSON.parse(localStorage.getItem(key)) ?? fallback; } catch { return fallback; } },
  set(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); return true; } catch { return false; } },
};
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
const dayKey = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const longDate = (d) => new Date(d).toLocaleDateString([], { weekday: 'long', month: 'long', day: 'numeric' });
const el = (tag, props = {}, ...children) => { const node = Object.assign(document.createElement(tag), props); node.append(...children); return node; };

/* ---------- settings (other saved fields are left as they are) ---------- */
const SKEY = 'nook.settings.v1';
const S = { len: 25, reduce: matchMedia('(prefers-reduced-motion: reduce)').matches, subject: 'Biology', ...store.get(SKEY, {}) };
const saveSettings = () => store.set(SKEY, S);

/* ---------- today ---------- */
function today() {
  const hour = new Date().getHours();
  $('date').textContent = longDate(Date.now());
  $('greet').textContent = hour < 12 ? 'Good morning, welcome in' : hour < 18 ? 'Good afternoon, welcome in' : 'Good evening, welcome in';
}

/* ---------- timer: counts against a fixed end time, so a background tab stays accurate ---------- */
let minutes = S.len === 50 ? 50 : 25, left = minutes * 60, endAt = 0, tick = null;
const clock = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
function paintTimer() {
  const text = clock(Math.ceil(left)), started = left < minutes * 60;
  $('time').textContent = text;
  $('fill').style.width = `${100 * (1 - left / (minutes * 60))}%`;
  $('start').textContent = tick ? 'Pause' : started ? 'Resume' : 'Start';
  $('tabTime').textContent = text;
  $('tabTime').hidden = !tick && !started;
  document.title = tick ? `${text} · Nook` : 'Nook';
  for (const b of $('modes').children) b.setAttribute('aria-pressed', String(+b.dataset.min === minutes));
}
function stop() { clearInterval(tick); tick = null; }
function step() {
  left = Math.max(0, (endAt - Date.now()) / 1000);
  if (!left) {
    stop();
    $('timerMsg').textContent = minutes === 5 ? 'Break over. Ready for another round?' : `Session finished. Nice work on ${S.subject}.`;
    left = minutes * 60;
  }
  paintTimer();
}
function resetTimer() { stop(); left = minutes * 60; $('timerMsg').textContent = ''; paintTimer(); }
$('start').onclick = () => {
  if (tick) { step(); stop(); } else { endAt = Date.now() + left * 1000; tick = setInterval(step, 250); $('timerMsg').textContent = ''; }
  paintTimer();
};
$('reset').onclick = resetTimer;
$('modes').onclick = (e) => { const b = e.target.closest('button'); if (b) { minutes = +b.dataset.min; resetTimer(); } };
$('subject').value = S.subject;
$('subject').onchange = () => { S.subject = $('subject').value; saveSettings(); };

/* ---------- goals ---------- */
const GKEY = 'nook.goals.v1', SUGGEST = ['Read a chapter', 'Revise my notes', 'One focus session', 'Tidy my desk'];
let G = store.get(GKEY, null);
if (!G || !G.days) G = { days: {} };
const todays = () => G.days[dayKey()] || (G.days[dayKey()] = []);
function unfinished() {
  const key = Object.keys(G.days).filter((k) => k < dayKey() && G.days[k].length).sort().pop();
  const have = todays().map((g) => g.text.toLowerCase());
  return key ? G.days[key].filter((g) => !g.done && !have.includes(g.text.toLowerCase())) : [];
}
function saveGoals() {
  $('goalMsg').textContent = store.set(GKEY, G) ? '' : 'This browser is not saving. Your goals will be lost on reload.';
  paintGoals();
}
function paintGoals() {
  const list = todays(), done = list.filter((g) => g.done).length;
  $('goals').replaceChildren(...list.map((g) => {
    const box = el('input', {
      type: 'checkbox', id: `g-${g.id}`, checked: g.done,
      onchange() { g.done = box.checked; saveGoals(); if (list.every((x) => x.done)) $('goalMsg').textContent = 'Every goal for today is done. Well done!'; },
    });
    const remove = el('button', { type: 'button', className: 'x', textContent: '×', onclick() { list.splice(list.indexOf(g), 1); saveGoals(); } });
    remove.setAttribute('aria-label', `Remove ${g.text}`);
    return el('li', {}, box, el('label', { htmlFor: box.id, textContent: g.text }), remove);
  }));
  $('count').textContent = list.length ? `${done} of ${list.length} done` : '';
  $('suggest').replaceChildren(...SUGGEST.filter((t) => !list.some((g) => g.text.toLowerCase() === t.toLowerCase())).slice(0, 3)
    .map((t) => el('button', { type: 'button', textContent: `+ ${t}`, onclick: () => addGoal(t) })));
  $('carry').disabled = !unfinished().length;
  $('clearDone').disabled = !done;
}
function addGoal(text) {
  text = text.trim().slice(0, 80);
  if (!text) return false;
  if (todays().length >= 12) { $('goalMsg').textContent = 'Twelve goals is the limit for a day. Remove one to add another.'; return false; }
  todays().push({ id: uid(), text, done: false });
  saveGoals();
  return true;
}
$('form').onsubmit = (e) => { e.preventDefault(); if (addGoal($('goal').value)) $('goal').value = ''; };
$('carry').onclick = () => { for (const g of unfinished().slice(0, 12 - todays().length)) todays().push({ id: uid(), text: g.text, done: false }); saveGoals(); };
$('clearDone').onclick = () => { G.days[dayKey()] = todays().filter((g) => !g.done); saveGoals(); };

/* ---------- notes ---------- */
const NKEY = 'nook.notebook.v1';
const blank = () => ({ id: uid(), title: '', text: '', created: Date.now() });
let N = store.get(NKEY, null);
if (!N || !Array.isArray(N.pages) || !N.pages.length) N = { pages: [blank()], cur: 0 };
N.cur = Math.min(Math.max(0, N.cur | 0), N.pages.length - 1);
let armed = null;
const words = (t) => (t.trim().match(/\S+/g) || []).length;
function noteStatus(ok = true) {
  const n = words($('text').value);
  $('saved').textContent = `${n} ${n === 1 ? 'word' : 'words'} · ${ok ? 'saved' : 'not saving in this browser'}`;
}
function paintContents() {
  $('contents').replaceChildren(...N.pages.map((p, i) => {
    const b = el('button', { type: 'button', onclick: () => turnTo(i) },
      el('b', { textContent: p.title || p.text.split('\n')[0] || 'Blank page' }),
      el('span', { textContent: new Date(p.created).toLocaleDateString([], { day: 'numeric', month: 'short' }) }));
    b.setAttribute('aria-current', String(i === N.cur));
    return el('li', {}, b);
  }));
}
function disarm() { armed = null; $('del').textContent = N.pages.length === 1 ? 'Clear page' : 'Delete page'; }
function paintNote() {
  const p = N.pages[N.cur];
  $('title').value = p.title;
  $('text').value = p.text;
  $('noteDate').textContent = p.created ? longDate(p.created) : '';
  $('pos').textContent = `${N.cur + 1} / ${N.pages.length}`;
  $('prev').disabled = N.cur === 0;
  $('next').disabled = N.cur === N.pages.length - 1;
  disarm();
  noteStatus();
  paintContents();
}
function turnTo(i) { N.cur = i; store.set(NKEY, N); paintNote(); }
$('title').oninput = $('text').oninput = () => {
  Object.assign(N.pages[N.cur], { title: $('title').value, text: $('text').value });
  noteStatus(store.set(NKEY, N));
  paintContents();
};
$('prev').onclick = () => turnTo(N.cur - 1);
$('next').onclick = () => turnTo(N.cur + 1);
$('new').onclick = () => {
  const last = N.pages[N.pages.length - 1];
  if (last.title || last.text) N.pages.push(blank());
  turnTo(N.pages.length - 1);
  $('text').focus();
};
$('del').onclick = () => {
  const p = N.pages[N.cur];
  if (armed !== p.id) {
    armed = p.id;
    $('del').textContent = 'Click again to confirm';
    setTimeout(() => { if (armed === p.id) disarm(); }, 3000);
    return;
  }
  if (N.pages.length === 1) Object.assign(p, { title: '', text: '' }); else N.pages.splice(N.cur, 1);
  turnTo(Math.min(N.cur, N.pages.length - 1));
};

/* ---------- mood tracker ---------- */
const MKEY = 'nook.mood.v1';
const MOODS = [
  { name: 'Low', c: '#9ea6c0', mouth: 'M10.5 22c1.5-2.6 3.3-3.6 5.5-3.6s4 1 5.5 3.6' },
  { name: 'Tired', c: '#A58C80', mouth: 'M11 21c1.6-.9 3.1-1.3 5-1.3s3.4.4 5 1.3' },
  { name: 'Okay', c: '#C9BBD4', mouth: 'M11.5 20.4h9' },
  { name: 'Good', c: '#C98F96', mouth: 'M10.5 18.8c1.5 2.8 3.3 3.8 5.5 3.8s4-1 5.5-3.8' },
  { name: 'Glowing', c: '#d3ac6b', mouth: 'M9.8 18.2c1.4 4.4 3.8 5.6 6.2 5.6s4.8-1.2 6.2-5.6z' },
];
let M = store.get(MKEY, null);
if (!M || !M.entries) M = { entries: {} };
let chosen = dayKey(), view = new Date(new Date().getFullYear(), new Date().getMonth(), 1);
function face(v) {
  const t = document.createElement('template');
  const eyes = v === 5
    ? '<path d="M9.5 13.2c.9-1.4 2.3-1.4 3.2 0M19.3 13.2c.9-1.4 2.3-1.4 3.2 0"/>'
    : '<circle class="fill" cx="11.6" cy="13.4" r="1.3"/><circle class="fill" cx="20.4" cy="13.4" r="1.3"/>';
  t.innerHTML = `<svg class="face" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="13"/>${eyes}<path d="${MOODS[v - 1].mouth}"/></svg>`;
  return t.content.firstChild;
}
const logged = (key) => (M.entries[key]?.mood > 0 ? M.entries[key] : null);
function editEntry(change) {
  const entry = M.entries[chosen] || (M.entries[chosen] = { mood: 0, note: '' });
  change(entry);
  if (!entry.mood && !entry.note) delete M.entries[chosen];
  store.set(MKEY, M);
  paintMood();
}
function paintMood() {
  const now = dayKey(), entry = M.entries[chosen];
  $('mDate').textContent = chosen === now ? 'How are you feeling today?' : `How did ${longDate(`${chosen}T12:00:00`)} feel?`;
  $('stamps').replaceChildren(...MOODS.map((m, i) => {
    const b = el('button', { type: 'button', onclick: () => editEntry((e) => { e.mood = e.mood === i + 1 ? 0 : i + 1; }) }, face(i + 1), m.name);
    b.style.setProperty('--tint', m.c);
    b.setAttribute('aria-pressed', String(entry?.mood === i + 1));
    return b;
  }));
  if (document.activeElement !== $('mNote')) $('mNote').value = entry?.note || '';

  const y = view.getFullYear(), mo = view.getMonth();
  $('mMonth').textContent = view.toLocaleDateString([], { month: 'long', year: 'numeric' });
  const cells = ['M', 'T', 'W', 'T', 'F', 'S', 'S'].map((d) => el('span', { textContent: d }));
  for (let i = (view.getDay() + 6) % 7; i > 0; i--) cells.push(el('i'));
  for (let d = 1; d <= new Date(y, mo + 1, 0).getDate(); d++) {
    const key = dayKey(new Date(y, mo, d)), e = logged(key);
    const b = el('button', { type: 'button', disabled: key > now, onclick() { chosen = key; paintMood(); } });
    if (e) {
      b.append(face(e.mood), el('small', { textContent: d }));
      b.style.setProperty('--tint', MOODS[e.mood - 1].c);
    } else b.textContent = d;
    b.className = [e && 'logged', key === now && 'today', key === chosen && 'sel'].filter(Boolean).join(' ');
    b.setAttribute('aria-label', longDate(`${key}T12:00:00`) + (e ? `: ${MOODS[e.mood - 1].name}` : ''));
    cells.push(b);
  }
  $('cal').replaceChildren(...cells);
  $('mNext').disabled = new Date(y, mo + 1, 1) > new Date();

  let streak = 0;
  const day = new Date();
  if (!logged(dayKey(day))) day.setDate(day.getDate() - 1);
  while (logged(dayKey(day))) { streak++; day.setDate(day.getDate() - 1); }
  const week = [...Array(7)].map((_, i) => { const d = new Date(); d.setDate(d.getDate() - i); return logged(dayKey(d)); }).filter(Boolean);
  $('mStreak').textContent = streak;
  $('mAvg').textContent = week.length ? (week.reduce((a, e) => a + e.mood, 0) / week.length).toFixed(1) : '–';
  $('mCount').textContent = Object.keys(M.entries).filter(logged).length;
}
$('mNote').oninput = () => editEntry((e) => { e.note = $('mNote').value; });
$('mPrev').onclick = () => { view = new Date(view.getFullYear(), view.getMonth() - 1, 1); paintMood(); };
$('mNext').onclick = () => { view = new Date(view.getFullYear(), view.getMonth() + 1, 1); paintMood(); };

/* ---------- settings ---------- */
function paintSettings() {
  for (const b of $('setLen').children) b.setAttribute('aria-pressed', String(+b.dataset.len === S.len));
  $('setMotion').checked = !!S.reduce;
  document.body.classList.toggle('still', !!S.reduce);
}
$('setLen').onclick = (e) => {
  const b = e.target.closest('button');
  if (!b) return;
  S.len = +b.dataset.len;
  saveSettings();
  paintSettings();
  if (!tick && left === minutes * 60 && minutes !== 5) { minutes = S.len; resetTimer(); }
};
$('setMotion').onchange = () => { S.reduce = $('setMotion').checked; saveSettings(); paintSettings(); };
const notesAsText = () => ['Nook notebook', `Exported ${new Date().toLocaleString()}`, '',
  ...N.pages.flatMap((p, i) => [`--- Page ${i + 1}${p.title ? `: ${p.title}` : ''} (${longDate(p.created)}) ---`, p.text || '(blank)', ''])].join('\n');
$('copy').onclick = async () => {
  try { await navigator.clipboard.writeText(notesAsText()); $('dataMsg').textContent = 'All notes copied.'; }
  catch { $('dataMsg').textContent = 'Copying was blocked. Try Export as text.'; }
};
$('export').onclick = () => {
  const a = el('a', { href: URL.createObjectURL(new Blob([notesAsText()], { type: 'text/plain' })), download: 'nook-notebook.txt' });
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  $('dataMsg').textContent = 'If no file appears, use Copy all notes.';
};
let wipeArmed = false;
$('wipe').onclick = () => {
  if (!wipeArmed) {
    wipeArmed = true;
    $('wipe').textContent = 'Click again to erase every note page';
    setTimeout(() => { wipeArmed = false; $('wipe').textContent = 'Clear notebook'; }, 3000);
    return;
  }
  wipeArmed = false;
  $('wipe').textContent = 'Clear notebook';
  N = { pages: [blank()], cur: 0 };
  store.set(NKEY, N);
  paintNote();
  $('dataMsg').textContent = 'Notebook cleared.';
};

/* ---------- study sounds, generated in the browser ---------- */
const CH = [
  { id: 'rain', name: 'Rain', v: 50, gain: .5 }, { id: 'fire', name: 'Crackling fire', v: 30, gain: 1.2 },
  { id: 'wind', name: 'Wind', v: 0, gain: 1.6 }, { id: 'clock', name: 'Clock ticking', v: 0, gain: 1 },
];
let ac = null, playing = false;
const gains = {};
function setLevel(c) { if (ac) gains[c.id].gain.setTargetAtTime((c.v / 100) * c.gain, ac.currentTime, .15); }
for (const c of CH) {
  const out = el('output', { textContent: c.v });
  const range = el('input', { type: 'range', id: `v-${c.id}`, min: 0, max: 100, value: c.v, oninput() { c.v = +range.value; out.textContent = c.v; setLevel(c); } });
  $('mix').append(el('label', {}, c.name, range, out));
}
function initAudio() {
  ac = new AudioContext();
  const master = ac.createGain();
  master.gain.value = .8;
  master.connect(ac.destination);
  for (const c of CH) { gains[c.id] = ac.createGain(); gains[c.id].gain.value = 0; gains[c.id].connect(master); }
  const noise = (brownNoise) => {
    const buf = ac.createBuffer(1, ac.sampleRate * 3, ac.sampleRate), d = buf.getChannelData(0);
    let last = 0;
    for (let i = 0; i < d.length; i++) {
      const w = Math.random() * 2 - 1;
      if (brownNoise) { last = (last + .02 * w) / 1.02; d[i] = last * 3.5; } else d[i] = w;
    }
    return buf;
  };
  const white = noise(false), brown = noise(true);
  const filter = (type, freq, q = 1) => { const f = ac.createBiquadFilter(); f.type = type; f.frequency.value = freq; f.Q.value = q; return f; };
  const loop = (buf, f, to) => { const s = ac.createBufferSource(); s.buffer = buf; s.loop = true; s.connect(f).connect(to); s.start(); };
  const burst = (f, level, length, to) => {
    const s = ac.createBufferSource(), g = ac.createGain(), t = ac.currentTime;
    s.buffer = white;
    g.gain.setValueAtTime(level, t);
    g.gain.exponentialRampToValueAtTime(.0001, t + length);
    s.connect(f).connect(g).connect(to);
    s.start(t, Math.random() * 2, length + .02);
  };
  loop(white, filter('bandpass', 1400, .35), gains.rain);
  loop(brown, filter('lowpass', 420), gains.fire);
  const wind = filter('bandpass', 380, 1.4), lfo = ac.createOscillator(), depth = ac.createGain();
  lfo.frequency.value = .08;
  depth.gain.value = 220;
  lfo.connect(depth).connect(wind.frequency);
  lfo.start();
  loop(brown, wind, gains.wind);
  setInterval(() => { if (playing && CH[1].v && Math.random() < .35) burst(filter('highpass', 1800 + Math.random() * 2500), .4 + Math.random() * .6, .03 + Math.random() * .05, gains.fire); }, 70);
  setInterval(() => { if (playing && CH[3].v) burst(filter('bandpass', 3200, 6), 1.6, .035, gains.clock); }, 1000);
  CH.forEach(setLevel);
}
$('play').onclick = () => {
  if (!ac) initAudio();
  playing = !playing;
  if (playing) ac.resume(); else ac.suspend();
  $('play').textContent = playing ? 'Stop sounds' : 'Play sounds';
};

/* ---------- tabs and addresses, so the back button works ---------- */
const VIEWS = ['room', 'notes', 'timer', 'goals', 'mood', 'settings', 'sounds'];
function show() {
  const name = location.hash.replace(/^#\/?/, '');
  const current = VIEWS.includes(name) ? name : 'room';
  for (const node of document.querySelectorAll('[data-for]')) node.hidden = !node.dataset.for.split(' ').includes(current);
  for (const b of document.querySelectorAll('.tabs [data-view]')) {
    if (b.dataset.view === current) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
  }
  closeMore();
  const target = { timer: $('timerCard'), goals: $('goalsCard') }[current];
  if (target) {
    target.scrollIntoView({ block: 'nearest' });
    target.classList.remove('flash');
    void target.offsetWidth;
    target.classList.add('flash');
    (current === 'goals' ? $('goal') : $('start')).focus({ preventScroll: true });
  } else scrollTo(0, 0);
}
function closeMore() { $('more').hidden = true; $('moreBtn').setAttribute('aria-expanded', 'false'); }
document.addEventListener('click', (e) => {
  if (e.target.closest('#moreBtn')) {
    const open = $('more').hidden;
    $('more').hidden = !open;
    $('moreBtn').setAttribute('aria-expanded', String(open));
    return;
  }
  const b = e.target.closest('[data-view]');
  if (b) location.hash = `/${b.dataset.view}`;
  if (!e.target.closest('#more') || b) closeMore();
});
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeMore(); });
addEventListener('hashchange', show);
// a tab left open overnight picks up the new day when you come back to it
document.addEventListener('visibilitychange', () => { if (!document.hidden) { today(); paintGoals(); paintMood(); } });

today();
paintTimer();
paintGoals();
paintNote();
paintMood();
paintSettings();
show();
