// Nook study journal. Saved data keeps the same keys and shapes as earlier versions of the app.
import { putPhoto, getPhoto, deletePhotos, shrink } from './photos.js';
import { render, toDocx, titleOf } from './document.js';
import { claudeSample, claudeDownloads, transcribe, explain } from './transcribe.js';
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
const S = { len: 25, chime: true, reduce: matchMedia('(prefers-reduced-motion: reduce)').matches, subject: 'Biology', ...store.get(SKEY, {}) };
const saveSettings = () => store.set(SKEY, S);

/* ---------- today ---------- */
function today() {
  const hour = new Date().getHours();
  $('date').textContent = longDate(Date.now());
  for (const n of document.querySelectorAll('[data-today]')) n.textContent = longDate(Date.now());
  const [first, last] = [lastDays()[0], lastDays()[6]];
  const md = (d) => d.toLocaleDateString([], { month: 'short', day: 'numeric' });
  for (const n of document.querySelectorAll('[data-week]')) n.textContent = `${md(first)} – ${md(last)}`;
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

/* minutes of focus per day, kept in their own key so nothing older changes */
const FKEY = 'nook.focus.v1';
const F = store.get(FKEY, null)?.days ? store.get(FKEY, null) : { days: {} };
function paintTally() {
  paintFocusLog();
  paintRounds();
  const d = F.days[dayKey()];
  $('tally').textContent = d?.sessions
    ? `${d.sessions} ${d.sessions === 1 ? 'session' : 'sessions'} · ${d.minutes} min focused today`
    : '';
}
function logFocus(min) {
  const d = F.days[dayKey()] || (F.days[dayKey()] = { sessions: 0, minutes: 0 });
  d.sessions += 1;
  d.minutes += min;
  d.subjects = d.subjects || {};
  d.subjects[S.subject] = (d.subjects[S.subject] || 0) + min;
  store.set(FKEY, F);
  paintTally();
}

/* the last seven days, oldest first, and a streak that only breaks once a whole day is missed */
const lastDays = (n = 7) => Array.from({ length: n }, (_, i) => { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - (n - 1 - i)); return d; });
function streak(hit) {
  const d = new Date();
  d.setHours(12, 0, 0, 0);
  if (!hit(dayKey(d))) d.setDate(d.getDate() - 1);
  let n = 0;
  while (hit(dayKey(d)) && n < 3650) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
const shortDay = (d) => d.toLocaleDateString([], { weekday: 'short' });
const plural = (n, one, many = `${one}s`) => `${n} ${n === 1 ? one : many}`;
const hm = (min) => (min >= 60 ? `${Math.floor(min / 60)}h ${String(min % 60).padStart(2, '0')}m` : `${min} min`);

function paintFocusLog() {
  const week = lastDays().map((d) => ({ d, m: F.days[dayKey(d)]?.minutes || 0, s: F.days[dayKey(d)]?.subjects || {} }));
  const total = week.reduce((a, x) => a + x.m, 0), todayMin = week[6].m;
  const run = streak((k) => (F.days[k]?.sessions || 0) > 0);
  $('focusStats').textContent = total
    ? `${todayMin ? `${hm(todayMin)} today` : 'Nothing yet today'}, ${hm(total)} this week.${run > 1 ? ` ${run} days running.` : ''}`
    : 'Nothing logged yet.';
  const top = Math.max(60, ...week.map((x) => x.m));
  $('focusChart').replaceChildren(...week.map((x, i) => {
    const bar = el('i');
    bar.style.height = `${Math.round((100 * x.m) / top)}%`;
    return el('div', { className: i === 6 ? 'day now' : 'day' }, el('small', { textContent: x.m ? `${x.m}` : '' }), el('div', { className: 'col' }, bar), el('span', { textContent: i === 6 ? 'today' : shortDay(x.d).toLowerCase() }));
  }));
  $('focusChart').setAttribute('aria-label', `Minutes focused: ${week.map((x, i) => `${i === 6 ? 'today' : shortDay(x.d)} ${x.m}`).join(', ')}`);
  const by = {};
  for (const x of week) for (const [k, v] of Object.entries(x.s)) by[k] = (by[k] || 0) + v;
  const rows = Object.entries(by).sort((a, b) => b[1] - a[1]);
  $('focusSubjects').replaceChildren(...(rows.length
    ? rows.map(([name, min]) => {
      const li = el('li', {}, el('span', { className: 'dot' }), el('b', { textContent: name }), el('span', { textContent: hm(min) }));
      li.style.setProperty('--dot', dotFor(name));
      li.style.setProperty('--w', `${Math.round((100 * min) / rows[0][1])}%`);
      return li;
    })
    : [el('li', { className: 'empty', textContent: 'Nothing yet.' })]));
}
function paintRounds() {
  const n = F.days[dayKey()]?.sessions || 0, filled = n === 0 ? 0 : n % 4 || 4;
  [...$('roundDots').children].forEach((dot, i) => dot.classList.toggle('on', i < filled));
  $('roundText').textContent = n === 0 ? 'Round 1 of 4' : filled === 4 ? '4 rounds done, take a long break' : `Round ${filled + 1} of 4`;
}
// a soft two-note bell, made in the browser
function chime() {
  if (!S.chime) return;
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    [[659.25, 0], [880, .28]].forEach(([freq, at]) => {
      const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + at;
      o.type = 'sine';
      o.frequency.value = freq;
      g.gain.setValueAtTime(0, t);
      g.gain.linearRampToValueAtTime(.22, t + .02);
      g.gain.exponentialRampToValueAtTime(.001, t + 1.6);
      o.connect(g).connect(ctx.destination);
      o.start(t);
      o.stop(t + 1.7);
    });
    setTimeout(() => ctx.close(), 2400);
  } catch { /* no sound available */ }
}
function step() {
  left = Math.max(0, (endAt - Date.now()) / 1000);
  if (!left) {
    stop();
    if (minutes !== 5) logFocus(minutes);
    chime();
    $('timerMsg').textContent = minutes === 5 ? 'Break’s over.' : `${minutes} min of ${S.subject} done. Break next.`;
    minutes = minutes === 5 ? (S.len === 50 ? 50 : 25) : 5;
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
// Space starts or pauses the timer, unless you are typing or on a button
const typing = (t) => t.closest('input, textarea, select, button, [contenteditable="true"], dialog');
document.addEventListener('keydown', (e) => {
  if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || typing(e.target)) return;
  if (e.code === 'Space' && !$('timerCard').closest('[hidden]')) { e.preventDefault(); $('start').click(); }
});
$('modes').onclick = (e) => { const b = e.target.closest('button'); if (b) { minutes = +b.dataset.min; resetTimer(); } };

/* subjects: a starter list plus your own */
const STARTERS = ['Biology', 'Literature', 'Maths', 'History', 'Art'];
const DOTS = ['#a9b596', '#C98F96', '#9ea6c0', '#d3ac6b', '#C9BBD4', '#A58C80'];
if (!Array.isArray(S.subjects)) S.subjects = [];
const subjects = () => [...STARTERS, ...S.subjects];
const dotFor = (name) => DOTS[Math.max(0, subjects().indexOf(name)) % DOTS.length];
function paintSubjects() {
  if (!subjects().includes(S.subject)) S.subject = STARTERS[0];
  $('subjectBtn').textContent = S.subject;
  $('subjectBtn').style.setProperty('--dot', dotFor(S.subject));
  $('subjectList').replaceChildren(...subjects().map((name) => {
    const choose = el('button', { type: 'button', className: 'opt', textContent: name, onclick() { S.subject = name; saveSettings(); paintSubjects(); closeMenu(true); } });
    choose.style.setProperty('--dot', dotFor(name));
    choose.setAttribute('aria-pressed', String(name === S.subject));
    const item = el('li', {}, choose);
    if (S.subjects.includes(name)) {
      const remove = el('button', {
        type: 'button', className: 'x', textContent: '×',
        onclick(e) {
          e.stopPropagation();
          S.subjects = S.subjects.filter((x) => x !== name);
          saveSettings();
          paintSubjects();
          $('subjectAdd').focus();
        },
      });
      remove.setAttribute('aria-label', `Remove ${name}`);
      item.append(remove);
    }
    return item;
  }));
}
function openMenu() {
  $('subjectMenu').hidden = false;
  $('subjectBtn').setAttribute('aria-expanded', 'true');
  $('subjectList').querySelector('[aria-pressed="true"]').focus({ preventScroll: true });
  $('subjectMenu').scrollIntoView({ block: 'nearest' });
}
function closeMenu(refocus) {
  $('subjectMenu').hidden = true;
  $('subjectBtn').setAttribute('aria-expanded', 'false');
  if (refocus) $('subjectBtn').focus();
}
function closeSubjectForm() {
  $('subjectForm').hidden = true;
  $('subjectName').value = '';
  $('picker').hidden = false;
  paintSubjects();
  $('subjectBtn').focus();
}
$('subjectBtn').onclick = () => ($('subjectMenu').hidden ? openMenu() : closeMenu());
$('subjectAdd').onclick = () => {
  closeMenu();
  $('picker').hidden = true;
  $('subjectForm').hidden = false;
  $('subjectName').focus();
};
document.addEventListener('pointerdown', (e) => { if (!e.target.closest('#picker')) closeMenu(); });
$('picker').addEventListener('focusout', (e) => { if (e.relatedTarget && !$('picker').contains(e.relatedTarget)) closeMenu(); });
$('picker').addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeMenu(true);
  if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
  e.preventDefault();
  if ($('subjectMenu').hidden) return openMenu();
  const items = [...$('subjectMenu').querySelectorAll('.opt, .slip-add')];
  const at = items.indexOf(document.activeElement);
  items[(at + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length].focus();
});
$('subjectForm').onsubmit = (e) => {
  e.preventDefault();
  const name = $('subjectName').value.trim();
  if (!name) return;
  const existing = subjects().find((x) => x.toLowerCase() === name.toLowerCase());
  if (!existing) S.subjects.push(name);
  S.subject = existing || name;
  saveSettings();
  closeSubjectForm();
};
$('subjectCancel').onclick = closeSubjectForm;
$('subjectName').onkeydown = (e) => { if (e.key === 'Escape') closeSubjectForm(); };
paintSubjects();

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
      onchange() { g.done = box.checked; saveGoals(); if (list.every((x) => x.done)) $('goalMsg').textContent = 'All done for today.'; },
    });
    const remove = el('button', { type: 'button', className: 'x', textContent: '×', onclick() { list.splice(list.indexOf(g), 1); saveGoals(); } });
    remove.setAttribute('aria-label', `Remove ${g.text}`);
    return el('li', {}, box, el('label', { htmlFor: box.id, textContent: g.text }), remove);
  }));
  $('count').textContent = list.length ? `${done} of ${list.length} done` : '';
  $('suggest').replaceChildren(...SUGGEST.filter((t) => !list.some((g) => g.text.toLowerCase() === t.toLowerCase())).slice(0, 3)
    .map((t) => el('button', { type: 'button', textContent: `+ ${t}`, onclick: () => addGoal(t) })));
  $('carry').disabled = !unfinished().length;
  paintGoalLog();
  $('clearDone').disabled = !done;
}
function paintGoalLog() {
  const week = lastDays().map((d) => ({ d, list: G.days[dayKey(d)] || [] }));
  const all = week.flatMap((x) => x.list), done = all.filter((g) => g.done).length;
  const full = week.filter((x) => x.list.length && x.list.every((g) => g.done)).length;
  const run = streak((k) => (G.days[k] || []).some((g) => g.done));
  $('goalStats').textContent = all.length
    ? `${done} of ${all.length} done this week.${full ? ` Everything ticked on ${plural(full, 'day')}.` : ''}${run > 1 ? ` ${run} days running.` : ''}`
    : 'No goals set this week.';
  $('goalWeek').replaceChildren(...week.map((x, i) => {
    const n = x.list.length, d = x.list.filter((g) => g.done).length;
    const li = el('li', { className: `${i === 6 ? 'now ' : ''}${!n ? 'none' : d === n ? 'full' : d ? 'part' : 'zero'}` },
      el('i', { className: 'ring' }),
      el('span', { textContent: i === 6 ? 'today' : shortDay(x.d).toLowerCase() }),
      el('b', { textContent: n ? `${d}/${n}` : '' }));
    li.style.setProperty('--p', n ? `${Math.round((100 * d) / n)}%` : '0%');
    li.title = n ? `${d} of ${n} goals done` : 'No goals';
    return li;
  }));
  const past = Object.keys(G.days).filter((k) => k < dayKey() && G.days[k].length).sort().reverse().slice(0, 4);
  $('goalPast').replaceChildren(...(past.length
    ? past.map((k) => {
      const [y, m, d] = k.split('-').map(Number);
      return el('section', { className: 'past' },
        el('h3', { textContent: longDate(new Date(y, m - 1, d)) }),
        el('ul', {}, ...G.days[k].map((g) => el('li', { className: g.done ? 'done' : '', textContent: g.text }))));
    })
    : [el('p', { className: 'empty', textContent: 'No earlier days yet.' })]));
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
  $('pageCount').textContent = N.pages.length === 1 ? '1 page' : `${N.pages.length} pages`;
  $('contents').replaceChildren(...N.pages.map((p, i) => {
    const b = el('button', { type: 'button', onclick: () => turnTo(i) },
      el('b', { textContent: p.title || p.text.split('\n')[0] || (p.photos?.length ? 'Photo notes' : 'Blank page') }),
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
  $('photoMsg').textContent = '';
  paintDocRow();
  paintPhotos();
}
function turnTo(i) { N.cur = i; store.set(NKEY, N); paintNote(); }
// Alt + arrows turn note pages, even while writing
document.addEventListener('keydown', (e) => {
  if (!e.altKey || e.ctrlKey || e.metaKey || !['ArrowLeft', 'ArrowRight'].includes(e.key) || document.querySelector('dialog[open]')) return;
  const i = N.cur + (e.key === 'ArrowLeft' ? -1 : 1);
  if (i < 0 || i >= N.pages.length) return;
  e.preventDefault();
  turnTo(i);
});
$('title').oninput = $('text').oninput = () => {
  Object.assign(N.pages[N.cur], { title: $('title').value, text: $('text').value });
  noteStatus(store.set(NKEY, N));
  paintContents();
};
$('prev').onclick = () => turnTo(N.cur - 1);
$('next').onclick = () => turnTo(N.cur + 1);
$('new').onclick = () => {
  const last = N.pages[N.pages.length - 1];
  if (last.title || last.text || last.photos?.length || last.doc) N.pages.push(blank());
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
  deletePhotos(p.photos || []);
  if (N.pages.length === 1) Object.assign(p, { title: '', text: '', photos: [], doc: undefined }); else N.pages.splice(N.cur, 1);
  turnTo(Math.min(N.cur, N.pages.length - 1));
};

/* ---------- photos of notes ---------- */
let shown = [], paintRun = 0;
async function paintPhotos() {
  const run = ++paintRun, ids = N.pages[N.cur].photos || [];
  let loaded = [];
  try {
    loaded = await Promise.all(ids.map(async (id) => ({ id, blob: await getPhoto(id) })));
  } catch {
    $('photoMsg').textContent = 'This browser could not open your saved photos.';
  }
  if (run !== paintRun) return;                       // the page was turned while loading
  for (const p of shown) URL.revokeObjectURL(p.url);
  shown = loaded.filter((p) => p.blob).map((p) => ({ id: p.id, url: URL.createObjectURL(p.blob) }));
}
async function addPhotos(files) {
  const pictures = [...files].filter((f) => f.type.startsWith('image/'));
  if (!pictures.length) { $('photoMsg').textContent = 'Only pictures can be added, such as JPG or PNG.'; return; }
  const page = N.pages[N.cur], failed = [];
  let full = false;
  $('addPhoto').disabled = true;
  $('photoMsg').textContent = 'Adding your photos…';
  for (const file of pictures) {
    let blob;
    try { blob = await shrink(file); } catch { failed.push(file.name); continue; }
    const id = uid();
    try { await putPhoto(id, blob); } catch { full = true; break; }
    if (!N.pages.includes(page)) { deletePhotos([id]); break; }      // page was deleted meanwhile
    (page.photos ||= []).push(id);
    if (!store.set(NKEY, N)) { page.photos.pop(); deletePhotos([id]); full = true; break; }
  }
  $('addPhoto').disabled = false;
  const added = page.photos?.length;
  paintContents();
  paintDocRow();
  await paintPhotos();
  $('photoMsg').textContent = full ? 'This browser could not save the photo. Its storage may be full or blocked.'
    : failed.length ? `Could not read ${failed.join(', ')}. Try a JPG or PNG.` : added ? 'Photo added.' : '';
}
$('addPhoto').onclick = () => $('photoInput').click();
$('photoInput').onchange = () => { addPhotos($('photoInput').files).finally(() => { $('photoInput').value = ''; }); };
// drop pictures anywhere on the notes page, or paste a screenshot
const notesArea = document.querySelector('.page.right');
const hasFiles = (e) => [...(e.dataTransfer?.types || [])].includes('Files');
document.addEventListener('dragover', (e) => { if (hasFiles(e)) e.preventDefault(); });
document.addEventListener('drop', (e) => {
  if (!hasFiles(e)) return;
  e.preventDefault();                                 // never let the browser navigate to the file
  if (notesArea.contains(e.target) && !document.querySelector('.notes').hidden) addPhotos(e.dataTransfer.files);
});
document.addEventListener('paste', (e) => {
  const files = [...(e.clipboardData?.files || [])].filter((f) => f.type.startsWith('image/'));
  if (files.length && !document.querySelector('.notes').hidden) { e.preventDefault(); addPhotos(files); }
});

let viewing = 0, removeArmed = false;
function paintViewer() {
  $('vImg').src = shown[viewing].url;
  $('vStage').classList.remove('zoomed');
  $('vPos').textContent = `${viewing + 1} / ${shown.length}`;
  $('vPrev').disabled = viewing === 0;
  $('vNext').disabled = viewing === shown.length - 1;
  removeArmed = false;
  $('vRemove').textContent = 'Remove photo';
}
function openViewer(i) { viewing = i; paintViewer(); $('viewer').showModal(); }
$('viewPhotos').onclick = async () => {
  await paintPhotos();
  if (shown.length) openViewer(0);
  else $('photoMsg').textContent = 'The saved photo could not be found in this browser.';
};
$('vPrev').onclick = () => { viewing--; paintViewer(); };
$('vNext').onclick = () => { viewing++; paintViewer(); };
$('vClose').onclick = () => $('viewer').close();
$('vImg').onclick = () => $('vStage').classList.toggle('zoomed');
$('viewer').onkeydown = (e) => {
  if (e.key === 'ArrowLeft' && viewing > 0) $('vPrev').click();
  if (e.key === 'ArrowRight' && viewing < shown.length - 1) $('vNext').click();
};
$('vRemove').onclick = async () => {
  if (!removeArmed) { removeArmed = true; $('vRemove').textContent = 'Click again to remove'; return; }
  const page = N.pages[N.cur], id = shown[viewing].id;
  page.photos = page.photos.filter((x) => x !== id);
  store.set(NKEY, N);
  $('viewer').close();
  await deletePhotos([id]);
  paintContents();
  paintDocRow();
  paintPhotos();
};

/* ---------- photos typed up into a document, shown on the note page ---------- */
let docPage = null, writing = null;                  // writing: { page, control, text }
const notices = new WeakMap();                        // last message for each note page
function paintDocRow() {
  const p = N.pages[N.cur], busy = writing?.page === p, has = !!p.doc;
  const text = busy ? writing.text : p.doc?.text || notices.get(p)?.partial || '';
  const count = p.photos?.length || 0;
  $('docRow').hidden = !count && !has;
  $('viewPhotos').hidden = !count;
  $('viewPhotos').textContent = count === 1 ? 'view photo' : `view ${count} photos`;
  $('docMake').hidden = busy || has;
  $('docMake').disabled = !!writing;
  $('docStop').hidden = !busy;
  for (const id of ['docExpand', 'docEdit', 'docSave', 'docCopy']) $(id).hidden = busy || !has;
  $('docRedo').hidden = busy || !has || !p.photos?.length;
  $('docRedo').disabled = !!writing;
  $('docStatus').textContent = busy ? (writing.text ? 'Writing…' : 'Reading your notes… this can take a minute.') : notices.get(p)?.message || '';
  $('docInline').hidden = !text;
  render($('docInline'), text);
  $('text').closest('.notes').classList.toggle('has-doc', !!text);
  $('text').placeholder = text ? 'Add your own notes here…' : 'Write here…';
}
function say(page, message, partial = '') {
  notices.set(page, { message, partial });
  if (page === N.pages[N.cur]) paintDocRow();
}
async function writeUp(page) {
  if (writing) return;
  const job = { page, control: new AbortController(), text: '' };
  writing = job;
  notices.delete(page);
  paintDocRow();
  try {
    const sample = await claudeSample;
    if (!sample) throw { code: 'no_claude' };
    const blobs = (await Promise.all((page.photos || []).map(getPhoto))).filter(Boolean);
    if (!blobs.length) throw { code: 'image_rejected' };
    if (job.control.signal.aborted) throw { code: 'cancelled' };
    const result = await transcribe(sample, blobs, S.subject, {
      signal: job.control.signal,
      onText(text) { job.text = text; if (page === N.pages[N.cur]) paintDocRow(); },
    });
    writing = null;
    if (!N.pages.includes(page)) return;
    page.doc = { text: result.text, made: Date.now() };
    if (!page.title) page.title = titleOf(result.text, '').slice(0, 60);
    const saved = store.set(NKEY, N);
    say(page, !saved ? 'Written, but this browser could not save it. Copy or download it now.'
      : result.truncated ? 'This was cut short. Put fewer photos on one page and redo.' : 'Check it against your photos: handwriting can be misread.');
    if (page === N.pages[N.cur]) { $('title').value = page.title; paintContents(); }
  } catch (e) {
    writing = null;
    const message = e.code === 'cancelled' ? 'Stopped.'
      : e.code === 'no_claude' ? 'Reading photos needs Claude, so it only works on your published page opened on claude.ai.' : explain(e.code);
    say(page, message, e.text || job.text);
  } finally {
    paintDocRow();
  }
}
$('docMake').onclick = $('docRedo').onclick = () => writeUp(N.pages[N.cur]);
$('docStop').onclick = () => writing?.control.abort();

// the larger view, also used for editing
function showDoc() {
  $('dSource').hidden = true;
  $('dPaper').hidden = false;
  $('dEdit').textContent = 'Edit';
  render($('dPaper'), docPage.doc.text);
}
function editDoc() {
  $('dSource').value = docPage.doc.text;
  $('dSource').hidden = false;
  $('dPaper').hidden = true;
  $('dEdit').textContent = 'Done editing';
  $('dSource').focus();
}
function openDoc() {
  docPage = N.pages[N.cur];
  $('dStatus').textContent = '';
  showDoc();
  $('docView').showModal();
}
$('docExpand').onclick = openDoc;
$('docEdit').onclick = () => { openDoc(); editDoc(); };
$('dEdit').onclick = () => ($('dSource').hidden ? editDoc() : showDoc());
$('dClose').onclick = () => $('docView').close();
$('docView').addEventListener('close', paintDocRow);
$('dSource').oninput = () => {
  docPage.doc.text = $('dSource').value;
  $('dStatus').textContent = store.set(NKEY, N) ? 'Saved' : 'This browser is not saving your changes.';
};

async function copyDoc(page, report) {
  try { await navigator.clipboard.writeText(page.doc.text); report('Document copied.'); }
  catch { report('Copying was blocked in this view.'); }
}
async function saveDoc(page, report) {
  const name = titleOf(page.doc.text, page.title || 'My notes').replace(/[\\/:*?"<>|]/g, ' ').trim().slice(0, 60) || 'My notes';
  const data = toDocx(page.doc.text), filename = `${name}.docx`;
  const downloads = await claudeDownloads;
  try {
    if (downloads) await downloads.save({ filename, data });
    else {
      const a = el('a', { href: URL.createObjectURL(data), download: filename });
      document.body.append(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    }
    report(`Saved ${filename}`);
  } catch (e) {
    report(e.code === 'declined' ? 'Download cancelled.' : 'The file could not be saved here. Use Copy instead.');
  }
}
const inDialog = (message) => { $('dStatus').textContent = message; };
const onPage = (message) => { $('docStatus').textContent = message; };
$('dCopy').onclick = () => copyDoc(docPage, inDialog);
$('dSave').onclick = () => saveDoc(docPage, inDialog);
$('docCopy').onclick = () => copyDoc(N.pages[N.cur], onPage);
$('docSave').onclick = () => saveDoc(N.pages[N.cur], onPage);

/* ---------- settings ---------- */
function paintSettings() {
  for (const b of $('setLen').children) b.setAttribute('aria-pressed', String(+b.dataset.len === S.len));
  $('setMotion').checked = !!S.reduce;
  $('setChime').checked = S.chime !== false;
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
$('setChime').onchange = () => { S.chime = $('setChime').checked; saveSettings(); if (S.chime) chime(); };
$('setMotion').onchange = () => { S.reduce = $('setMotion').checked; saveSettings(); paintSettings(); };
const notesAsText = () => ['Nook notebook', `Exported ${new Date().toLocaleString()}`, '',
  ...N.pages.flatMap((p, i) => [`--- Page ${i + 1}${p.title ? `: ${p.title}` : ''} (${longDate(p.created)}) ---`, p.text || '(blank)', ...(p.doc ? ['', p.doc.text] : []), ...(p.photos?.length ? [`[${p.photos.length} photo(s) not included]`] : []), ''])].join('\n');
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
    $('wipe').textContent = 'Click again to erase all pages and photos';
    setTimeout(() => { wipeArmed = false; $('wipe').textContent = 'Clear notebook'; }, 3000);
    return;
  }
  wipeArmed = false;
  $('wipe').textContent = 'Clear notebook';
  deletePhotos(N.pages.flatMap((p) => p.photos || []));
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
  const range = el('input', { type: 'range', id: `v-${c.id}`, min: 0, max: 100, value: c.v, oninput() { c.v = +range.value; out.textContent = c.v; range.style.setProperty('--v', `${c.v}%`); setLevel(c); } });
  range.style.setProperty('--v', `${c.v}%`);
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
const VIEWS = ['room', 'notes', 'timer', 'goals', 'settings', 'sounds'];
function show() {
  const name = location.hash.replace(/^#\/?/, '');
  const current = VIEWS.includes(name) ? name : 'room';
  for (const node of document.querySelectorAll('[data-for]')) node.hidden = !node.dataset.for.split(' ').includes(current);
  for (const b of document.querySelectorAll('.tabs [data-view]')) {
    if (b.dataset.view === current) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
  }
  document.body.dataset.view = current;
  $('moreBtn').classList.toggle('on', current === 'sounds');
  // on phones the tabs scroll sideways: keep the open one in sight
  const tab = current === 'sounds' ? $('moreBtn') : document.querySelector(`.tabs [data-view="${current}"]`);
  const row = tab?.parentElement;
  if (row && row.scrollWidth > row.clientWidth) row.scrollTo({ left: tab.offsetLeft - (row.clientWidth - tab.offsetWidth) / 2 });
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
document.addEventListener('visibilitychange', () => { if (!document.hidden) { today(); paintGoals(); paintTally(); } });

today();
paintTimer();
paintTally();
paintGoals();
paintNote();
paintSettings();
show();
