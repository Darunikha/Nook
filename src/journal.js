// Nook study journal. Saved data keeps the same keys and shapes as earlier versions of the app.
import { putPhoto, getPhoto, deletePhotos, shrink, allPhotos, replacePhotos } from './photos.js';
import { render, toDocx, titleOf } from './document.js';
import { claudeSample, claudeDownloads, transcribe, explain } from './transcribe.js';
import { mondayOf, weekBefore, weekStats, compose } from './letter.js';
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

/* ---------- lock screen: a password for this browser. It stops casual opening; it does not encrypt your notes ---------- */
const AKEY = 'nook.auth.v1', OPEN = 'nook.open';
let A = store.get(AKEY, null); // { name, salt, hash }, { skipped: true, name? } or nothing yet
const hasPass = () => !!A?.hash;
const session = {
  get() { try { return sessionStorage.getItem(OPEN) === '1'; } catch { return false; } },
  set(on) { try { if (on) sessionStorage.setItem(OPEN, '1'); else sessionStorage.removeItem(OPEN); } catch { /* stays unlocked for this load only */ } },
};
const newSalt = () => {
  const bytes = new Uint8Array(16);
  if (globalThis.crypto?.getRandomValues) crypto.getRandomValues(bytes); else bytes.forEach((_, i) => { bytes[i] = Math.random() * 256; });
  return [...bytes].map((b) => b.toString(16).padStart(2, '0')).join('');
};
async function hashPass(pass, salt) {
  const enc = new TextEncoder();
  if (globalThis.crypto?.subtle) {
    const key = await crypto.subtle.importKey('raw', enc.encode(pass), 'PBKDF2', false, ['deriveBits']);
    const bits = await crypto.subtle.deriveBits({ name: 'PBKDF2', salt: enc.encode(salt), iterations: 150000, hash: 'SHA-256' }, key, 256);
    return [...new Uint8Array(bits)].map((b) => b.toString(16).padStart(2, '0')).join('');
  }
  let h = 5381; // this browser has no crypto here, so fall back to a plain string hash
  for (const c of salt + pass) h = ((h * 33) ^ c.charCodeAt(0)) >>> 0;
  return `x${h.toString(16)}`;
}
// a recovery code is shown once, so a forgotten password never costs the journal
const CODE_CHARS = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';
const newCode = () => {
  const bytes = new Uint8Array(12);
  if (globalThis.crypto?.getRandomValues) crypto.getRandomValues(bytes); else bytes.forEach((_, i) => { bytes[i] = Math.random() * 256; });
  const chars = [...bytes].map((b) => CODE_CHARS[b % CODE_CHARS.length]).join('');
  return `${chars.slice(0, 4)}-${chars.slice(4, 8)}-${chars.slice(8)}`;
};
const normCode = (c) => c.toUpperCase().replace(/[^A-Z0-9]/g, '');
async function makeRecovery() {
  const code = newCode(), salt = newSalt();
  return { code, rec: { salt, hash: await hashPass(normCode(code), salt) } };
}
const guarded = () => [document.querySelector('.tabs'), $('more'), document.querySelector('.book')];
let lockMode = 'setup', fromSettings = false, fails = 0, eraseArmed = false;
function showLock(mode, fromS = false) {
  lockMode = mode;
  fromSettings = fromS;
  const setup = mode === 'setup';
  $('lock').hidden = false;
  document.body.classList.add('locked');
  for (const n of guarded()) n.inert = true;
  $('lockHello').textContent = setup ? 'your study journal' : `welcome back, ${A.name}`;
  $('nameRow').hidden = $('confirmRow').hidden = $('lockNote').hidden = !setup;
  $('lockGo').textContent = setup ? 'Create my journal' : 'Open';
  $('lockSkip').textContent = fromS ? 'Cancel' : 'Skip for now';
  $('lockSkip').hidden = !setup;
  $('lockForgot').hidden = setup;
  $('forgotBox').hidden = true;
  $('lockMain').hidden = false;
  $('recoveryBox').hidden = true;
  $('lockPass').autocomplete = setup ? 'new-password' : 'current-password';
  $('lockPass').type = 'password';
  $('lockShow').textContent = 'show';
  $('lockName').value = A?.name || '';
  $('lockPass').value = $('lockPass2').value = '';
  $('lockMsg').textContent = '';
  $('lockGo').disabled = false;
  setTimeout(() => (setup ? $('lockName') : $('lockPass')).focus(), 0);
}
function hideLock() {
  $('lock').hidden = true;
  document.body.classList.remove('locked');
  for (const n of guarded()) n.inert = false;
  session.set(true);
  today();
  paintPrivacy();
  show();
}
function lockApp() { session.set(false); showLock('login'); }
function complain(text, field) {
  $('lockMsg').textContent = text;
  $(field).focus();
  $('lockForm').classList.remove('shake');
  void $('lockForm').offsetWidth;
  $('lockForm').classList.add('shake');
}
$('lockForm').onsubmit = async (e) => {
  e.preventDefault();
  const pass = $('lockPass').value;
  if (lockMode === 'setup') {
    const name = $('lockName').value.trim();
    if (!name) return complain('What should I call you?', 'lockName');
    if (pass.length < 4) return complain('Use at least 4 characters.', 'lockPass');
    if (pass !== $('lockPass2').value) return complain('The two passwords don’t match.', 'lockPass2');
    $('lockGo').disabled = true;
    const salt = newSalt(), { code, rec } = await makeRecovery();
    A = { name, salt, hash: await hashPass(pass, salt), rec };
    store.set(AKEY, A);
    $('lockMain').hidden = true;
    $('lockHello').textContent = 'keep this safe';
    $('recCode').textContent = code;
    $('recoveryBox').hidden = false;
    $('recCopy').textContent = 'Copy code';
    $('recDone').focus();
    return;
  }
  $('lockGo').disabled = true;
  if (await hashPass(pass, A.salt) === A.hash) { fails = 0; hideLock(); return; }
  fails += 1;
  $('lockPass').value = '';
  complain('That isn’t the right password.', 'lockPass');
  setTimeout(() => { $('lockGo').disabled = false; }, Math.min(fails, 6) * 700); // slows down guessing
};
$('lockShow').onclick = () => {
  const hidden = $('lockPass').type === 'password';
  $('lockPass').type = hidden ? 'text' : 'password';
  $('lockShow').textContent = hidden ? 'hide' : 'show';
};
$('lockSkip').onclick = () => {
  if (!fromSettings) { A = { ...(A || {}), skipped: true }; store.set(AKEY, A); hideLock(); return; }
  $('lock').hidden = true;
  document.body.classList.remove('locked');
  for (const n of guarded()) n.inert = false;
};
$('recDone').onclick = hideLock;
$('recCopy').onclick = async () => {
  try { await navigator.clipboard.writeText($('recCode').textContent); $('recCopy').textContent = 'Copied'; }
  catch { $('recCopy').textContent = 'Copy blocked, write it down'; }
};
$('lockForgot').onclick = () => {
  $('forgotBox').hidden = !$('forgotBox').hidden;
  $('recForm').hidden = !A.rec;
  $('noRec').hidden = !!A.rec;
  $('lockMsg').textContent = '';
  if (!$('forgotBox').hidden) (A.rec ? $('recInput') : $('dropLock')).focus();
};
async function recover() {
  if (!A.rec) return;
  if (await hashPass(normCode($('recInput').value), A.rec.salt) !== A.rec.hash) { $('recInput').value = ''; return complain('That code doesn’t match.', 'recInput'); }
  const pass = $('recPass').value;
  if (pass.length < 4) return complain('Use at least 4 characters for the new password.', 'recPass');
  const salt = newSalt();
  A = { ...A, salt, hash: await hashPass(pass, salt) };
  store.set(AKEY, A);
  fails = 0;
  $('recInput').value = $('recPass').value = '';
  hideLock();
}
$('recGo').onclick = recover;
for (const id of ['recInput', 'recPass']) $(id).onkeydown = (e) => { if (e.key === 'Enter') { e.preventDefault(); recover(); } };
let dropArmed = false;
$('dropLock').onclick = () => {
  if (!dropArmed) {
    dropArmed = true;
    $('dropLock').textContent = 'Click again to remove the password';
    setTimeout(() => { dropArmed = false; $('dropLock').textContent = 'Remove password, keep my notes'; }, 4000);
    return;
  }
  A = { name: A.name, skipped: true };
  store.set(AKEY, A);
  hideLock();
};
$('eraseAll').onclick = () => {
  if (!eraseArmed) {
    eraseArmed = true;
    $('eraseAll').textContent = 'Click again to erase it all';
    setTimeout(() => { eraseArmed = false; $('eraseAll').textContent = 'Last resort: erase everything and start over'; }, 4000);
    return;
  }
  for (const k of Object.keys(localStorage)) if (k.startsWith('nook.')) localStorage.removeItem(k);
  session.set(false);
  try { indexedDB.deleteDatabase('nook-photos'); } catch { /* nothing to remove */ }
  location.hash = '';
  location.reload();
};
function paintPrivacy() {
  const on = hasPass();
  $('lockBtn').hidden = $('lockNow').hidden = $('removeBtn').hidden = $('codeBtn').hidden = !on;
  $('setPass').hidden = on;
  if (!on) $('removeForm').hidden = true;
  $('privacyNote').textContent = on
    ? `Nook asks for your password when you open it. ${A.rec ? 'Your recovery code gets you back in if you forget it.' : 'Make a recovery code so a forgotten password never costs you your notes.'} Notes are not encrypted.`
    : 'No password yet, so anyone who opens this browser can read your journal.';
}
$('setPass').onclick = () => showLock('setup', true);
$('lockNow').onclick = $('lockBtn').onclick = lockApp;
let privacyAction = 'remove';
function askPassword(action) {
  privacyAction = action;
  $('removeForm').hidden = false;
  $('removeForm').querySelector('button').textContent = action === 'remove' ? 'Remove' : 'Make code';
  $('privacyMsg').textContent = '';
  $('removeInput').focus();
}
$('removeBtn').onclick = () => askPassword('remove');
$('codeBtn').onclick = () => askPassword('code');
$('removeForm').onsubmit = async (e) => {
  e.preventDefault();
  if (await hashPass($('removeInput').value, A.salt) !== A.hash) { $('privacyMsg').textContent = 'That isn’t the right password.'; return; }
  $('removeInput').value = '';
  if (privacyAction === 'code') {
    const { code, rec } = await makeRecovery();
    A = { ...A, rec };
    store.set(AKEY, A);
    $('removeForm').hidden = true;
    $('privacyMsg').textContent = `Your new recovery code is ${code}. Write it down: it replaces the old one and is shown only once.`;
  } else {
    A = { name: A.name, skipped: true };
    store.set(AKEY, A);
    $('privacyMsg').textContent = 'Password removed.';
  }
  paintPrivacy();
};
function initLock() {
  paintPrivacy();
  if (A === null) showLock('setup');
  else if (hasPass() && !session.get()) showLock('login');
}

/* ---------- today ---------- */
function today() {
  const hour = new Date().getHours();
  $('date').textContent = longDate(Date.now());
  for (const n of document.querySelectorAll('[data-today]')) n.textContent = longDate(Date.now());
  const [first, last] = [lastDays()[0], lastDays()[6]];
  const md = (d) => d.toLocaleDateString([], { month: 'short', day: 'numeric' });
  for (const n of document.querySelectorAll('[data-week]')) n.textContent = `${md(first)} – ${md(last)}`;
  const part = hour < 12 ? 'Good morning' : hour < 18 ? 'Good afternoon' : 'Good evening';
  $('greet').textContent = A?.name ? `${part}, ${A.name}` : `${part}, welcome in`;
}

/* ---------- timer: counts against a fixed end time, so a background tab stays accurate ---------- */
let minutes = S.len === 50 ? 50 : 25, lastFocus = minutes, left = minutes * 60, endAt = 0, tick = null;
let up = !!S.countUp, elapsed = 0, beganAt = 0, bloomed = false;
const clock = (s) => {
  const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60);
  return `${h ? `${h}:${String(m).padStart(2, '0')}` : String(m).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
};
const secondsNow = () => (up ? Math.floor(elapsed) : Math.ceil(left));
const began = () => (up ? elapsed > 0 : left < minutes * 60);
const resting = () => !up && minutes === 5;
const progress = () => (up ? (elapsed % 3600) / 3600 : 1 - left / (minutes * 60));
// 0 to 3 while it grows, 4 once it has bloomed
function growth() {
  if (bloomed && !began()) return 4;
  if (resting()) return 0;
  if (up) { const m = elapsed / 60; return m >= 30 ? 3 : m >= 15 ? 2 : m >= 5 ? 1 : 0; }
  return Math.min(3, Math.floor(progress() * 4));
}

const heart = (x, y, n) => `<g transform="translate(${x} ${y})"><path class="heart h${n}" d="M0 7C-12-1-7-10 0-4C7-10 12-1 0 7z" fill="#E39AA2"/></g>`;

// outfits the seedling earns, by the number of days you've studied
const OUTFITS = {
  bow: { days: 3, art: '<g transform="translate(70 90) rotate(-28)"><use href="#bow" x="-17" y="-12" width="34" height="24"/></g>' },
  glasses: { days: 7, art: '<g fill="#fff" fill-opacity=".18" stroke="#7d665c" stroke-width="2.4"><circle cx="86" cy="121" r="11"/><circle cx="114" cy="121" r="11"/><path d="M97 120q3-3 6 0M75 119l-8-3M125 119l8-3" fill="none" stroke-linecap="round"/></g>' },
  hat: { days: 14, art: '<g transform="translate(130 89) rotate(24)"><path d="M-17 2C-17-20 17-20 17 2z" fill="#C9BBD4" stroke="#a894bb" stroke-width="1.6"/><ellipse cx="0" cy="2" rx="25" ry="5.500" fill="#d8cde2" stroke="#a894bb" stroke-width="1.6"/><path d="M-16-3q16 5 32 0" fill="none" stroke="#C98F96" stroke-width="3.500"/></g>' },
};

// the time of year: snow and a scarf in December, blossoms from March to May
const SEASON = ((m) => (m === 11 ? 'winter' : m >= 2 && m <= 4 ? 'spring' : ''))(new Date().getMonth());
const SCARF = '<g fill="none" stroke-linecap="round"><path d="M57 140q43 23 86 0" stroke="#c4626c" stroke-width="11"/><path d="M122 149l7 17" stroke="#c4626c" stroke-width="11"/><path d="M57 140q43 23 86 0M122 149l7 17" stroke="#f7dcdd" stroke-width="2.500" stroke-dasharray="3 9"/></g>';
if (SEASON) {
  const sky = el('div', { className: `season ${SEASON}` });
  sky.setAttribute('aria-hidden', 'true');
  for (let i = 0; i < 16; i++) {
    const bit = el('i');
    // spread across the screen; a negative delay means some are already mid-air when you arrive
    bit.style.cssText = `left:${(i + Math.random()) * (100 / 16)}%;--size:${10 + Math.random() * 9}px;--sway:${Math.random() * 90 - 45}px;--time:${11 + Math.random() * 9}s;--wait:${-Math.random() * 20}s`;
    sky.append(bit);
  }
  document.body.append(sky);
}

/* the seedling: a round little bulb that sprouts, grows a bud and blooms */
const INK = '#594038';
function plantSVG(stage, face = 'awake', wear = []) {
  const leaf = (d, c) => `<path d="${d}" fill="${c}"/>`;
  const eyes = face === 'sleep'
    ? `<path d="M80 122q6 6 12 0M108 122q6 6 12 0" fill="none" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>`
    : face === 'happy'
      ? `<path d="M80 125q6-8 12 0M108 125q6-8 12 0" fill="none" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>`
      : `<g class="blink"><circle cx="86" cy="121" r="5" fill="${INK}"/><circle cx="114" cy="121" r="5" fill="${INK}"/><circle cx="87.6" cy="119.3" r="1.6" fill="#fff"/><circle cx="115.6" cy="119.3" r="1.6" fill="#fff"/></g>`;
  const mouth = face === 'happy'
    ? `<path d="M88 132q12 17 24 0z" fill="${INK}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/><ellipse cx="100" cy="137.5" rx="5.5" ry="2.6" fill="#EBA9AE"/>`
    : `<path d="M94 133q6 6 12 0" fill="none" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>`;
  const stem = (y) => `<path d="M100 80V${y}" stroke="#8f9c7a" stroke-width="4" stroke-linecap="round" fill="none"/>`;
  const petals = [0, 51, 103, 154, 206, 257, 309].map((a) => `<ellipse cx="0" cy="-14" rx="8.5" ry="14" transform="rotate(${a})" fill="#EBC6C9" stroke="#C98F96" stroke-width="1.6"/>`).join('');
  const top = [
    '',
    stem(62) + leaf('M100 68c-11 0-17-6-18-13 9-1 17 3 18 13z', '#a9b596') + leaf('M100 63c10 0 16-6 17-13-9-1-16 3-17 13z', '#b8c2a3'),
    stem(44) + leaf('M100 68c-14 0-22-7-24-16 12-1 22 4 24 16z', '#a9b596') + leaf('M100 58c13 0 21-7 23-16-12-1-21 4-23 16z', '#b8c2a3') + leaf('M100 48c-7-1-11-5-11-10 6 0 10 3 11 10z', '#a9b596'),
    stem(52) + leaf('M100 72c-13 0-20-6-22-14 11-1 20 3 22 14z', '#a9b596') + leaf('M100 66c12 0 19-6 21-14-11-1-19 3-21 14z', '#b8c2a3')
      + '<path d="M100 54c-12-4-15-17-10-28 6 2 10 7 10 11 0-4 4-9 10-11 5 11 2 24-10 28z" fill="#C98F96"/><path d="M96 40c-2-5-2-8-1-10" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2" stroke-linecap="round"/><path d="M89 52c4 4 7 5 11 5s7-1 11-5c-4-1-7-1-11-1s-7 0-11 1z" fill="#a9b596"/>',
    stem(48) + leaf('M100 72c-13 0-20-6-22-14 11-1 20 3 22 14z', '#a9b596') + leaf('M100 66c12 0 19-6 21-14-11-1-19 3-21 14z', '#b8c2a3')
      + `<g transform="translate(100 34)">${petals}<circle r="7" fill="#C9BBD4" stroke="#a894bb" stroke-width="1.4"/></g>`,
  ][stage];
  const k = 1 + stage * 0.035;
  return `<svg viewBox="0 0 200 180" aria-hidden="true"><ellipse cx="100" cy="162" rx="60" ry="11" fill="#d6bfae"/>`
    + `<g transform="translate(100 160) scale(${k}) translate(-100 -160)"><g class="bounce">`
    + `<path d="M100 74c30 0 50 22 50 46 0 22-20 38-50 38s-50-16-50-38c0-24 20-46 50-46z" fill="#F4D3D1" stroke="#E3B2B6" stroke-width="2"/>`
    + `<ellipse cx="76" cy="95" rx="10" ry="5.5" transform="rotate(-32 76 95)" fill="#fff" fill-opacity=".6"/>`
    + `<ellipse cx="73" cy="134" rx="8" ry="4.5" fill="#EBA9AE" fill-opacity=".65"/><ellipse cx="127" cy="134" rx="8" ry="4.5" fill="#EBA9AE" fill-opacity=".65"/>`
    + `${face === 'sleep' ? '<g class="zzz" font-family="Caveat, cursive" font-weight="700" fill="#a894bb"><text class="z1" x="162" y="122" font-size="20">z</text><text class="z2" x="174" y="102" font-size="26">z</text></g>' : ''}<g class="calm">${eyes}${mouth}</g><g class="glad"><path d="M80 125q6-8 12 0M108 125q6-8 12 0" fill="none" stroke="${INK}" stroke-width="3" stroke-linecap="round"/><path d="M88 132q12 17 24 0z" fill="${INK}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/><ellipse cx="100" cy="137.5" rx="5.5" ry="2.6" fill="#EBA9AE"/></g>${top}${SEASON === 'winter' ? SCARF : ''}${wear.map((k) => OUTFITS[k].art).join('')}</g></g>`
    + `<ellipse cx="100" cy="164" rx="58" ry="9" fill="#d6bfae"/>${heart(46, 92, 1)}${heart(156, 76, 2)}</svg>`;
}
// one pressed flower for the garden: more petals for a longer session, coloured by subject
function flowerSVG(min, color) {
  const kind = min < 20 ? 0 : min < 35 ? 1 : min < 50 ? 2 : 3;
  const n = [5, 6, 7, 9][kind], len = [7, 8.5, 10, 11][kind];
  const petals = Array.from({ length: n }, (_, i) => `<ellipse cx="0" cy="${-len}" rx="${(len * 0.55).toFixed(1)}" ry="${len}" transform="rotate(${(i * 360) / n})" fill="${color}" fill-opacity=".72" stroke="#7d665c" stroke-opacity=".45" stroke-width="1"/>`).join('');
  return `<svg viewBox="-24 -24 48 62" aria-hidden="true"><path d="M0 4C1 18 -1 26 -3 35" fill="none" stroke="#8f9c7a" stroke-width="2.2" stroke-linecap="round"/><path d="M-1 24c-7 0-11-4-12-9 7-1 11 3 12 9z" fill="#a9b596"/>${petals}<circle r="${(len * 0.38).toFixed(1)}" fill="#f1dca3" stroke="#c9a85c" stroke-width=".8"/></svg>`;
}
const gardenSeed = (i) => ((i * 37) % 21) - 10; // a small tilt, so no two look pressed the same

/* the Study Room card: a candle that burns down with your session, and a steaming cup for breaks */
const CANDLE = `<svg viewBox="14 -14 132 184" aria-hidden="true">
<defs><radialGradient id="glowFill" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffe3a6" stop-opacity=".9"/><stop offset="1" stop-color="#ffe3a6" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="80" cy="152" rx="54" ry="10" fill="#C9BBD4" stroke="#a894bb" stroke-width="1.4"/><ellipse cx="80" cy="149" rx="40" ry="6" fill="#d8cde2"/>
<g class="zzz" font-family="Caveat, cursive" font-weight="700" fill="#a894bb"><text class="z1" x="106" y="110" font-size="17">z</text><text class="z2" x="118" y="94" font-size="22">z</text></g>
<g class="bounce"><rect class="c-body" x="60" y="42" width="40" height="104" rx="5" fill="#F7EFE4" stroke="#E3B2B6" stroke-width="1.6"/>
<rect x="60.8" y="138" width="38.4" height="7.4" rx="3" fill="#EBC6C9"/>
<g class="face"><ellipse cx="68" cy="131" rx="4.6" ry="2.8" fill="#EBA9AE" fill-opacity=".7"/><ellipse cx="92" cy="131" rx="4.6" ry="2.8" fill="#EBA9AE" fill-opacity=".7"/>
<g class="eyes-open"><circle cx="72" cy="124" r="3" fill="${INK}"/><circle cx="88" cy="124" r="3" fill="${INK}"/><circle cx="73" cy="123" r="1" fill="#fff"/><circle cx="89" cy="123" r="1" fill="#fff"/></g>
<path class="eyes-shut" d="M68.5 124q3.5 3.5 7 0M84.5 124q3.5 3.5 7 0" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>
<path class="eyes-glad" d="M68.5 125.5q3.5-5 7 0M84.5 125.5q3.5-5 7 0" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>
<path class="smile" d="M76.5 131q3.5 3.5 7 0" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>
<g class="grin"><path d="M72.5 130q7.5 11 15 0z" fill="${INK}" stroke="${INK}" stroke-width="2" stroke-linejoin="round"/><ellipse cx="80" cy="133.4" rx="3.4" ry="1.7" fill="#EBA9AE"/></g></g>
<g class="c-top" transform="translate(0 42)">
<ellipse cx="80" cy="0" rx="20" ry="4.5" fill="#fffaf3" stroke="#E3B2B6" stroke-width="1.4"/><rect x="61" y="0" width="8" height="15" rx="4" fill="#fffaf3" stroke="#E3B2B6" stroke-width="1.2"/>
<path d="M80 0v-10" stroke="${INK}" stroke-width="2.4" stroke-linecap="round"/>
<circle class="glow" cx="80" cy="-30" r="36" fill="url(#glowFill)"/>
<g class="flame"><path d="M80 -9C70 -20 73 -34 80 -48C87 -34 90 -20 80 -9z" fill="#F2B38A"/><path d="M80 -10C75 -18 77 -27 80 -34C83 -27 85 -18 80 -10z" fill="#FFE3A6"/></g>
<g class="smoke" fill="none" stroke="#A58C80" stroke-width="2.2" stroke-linecap="round"><path class="w1" d="M80 -11c-6-8 6-14 0-24"/><path class="w2" d="M82 -11c6-8-5-14 1-22"/></g>
</g>
</g>
<circle class="mote m1" cx="52" cy="70" r="2" fill="#f6d28f"/><circle class="mote m2" cx="110" cy="84" r="1.6" fill="#f6d28f"/><circle class="mote m3" cx="102" cy="56" r="1.8" fill="#f6d28f"/>
<use href="#bow" x="104" y="134" width="34" height="24"/>${heart(42, 108, 1)}${heart(118, 92, 2)}</svg>`;
const CUP = `<svg viewBox="14 -14 132 184" aria-hidden="true">
<ellipse cx="80" cy="154" rx="56" ry="10" fill="#C9BBD4" stroke="#a894bb" stroke-width="1.4"/><ellipse cx="80" cy="151" rx="42" ry="6" fill="#d8cde2"/>
<g class="zzz" font-family="Caveat, cursive" font-weight="700" fill="#a894bb"><text class="z1" x="110" y="84" font-size="17">z</text><text class="z2" x="122" y="68" font-size="22">z</text></g>
<g class="bounce"><path d="M117 112c20-4 22 22 2 26" fill="none" stroke="#C98F96" stroke-width="7" stroke-linecap="round"/>
<path d="M42 100h76v14c0 24-17 38-38 38s-38-14-38-38z" fill="#F4D3D1" stroke="#E3B2B6" stroke-width="1.8"/>
<ellipse cx="80" cy="100" rx="38" ry="8" fill="#f7e0d6" stroke="#E3B2B6" stroke-width="1.6"/><ellipse cx="80" cy="101" rx="32" ry="5.4" fill="#c99872"/>
<g class="face"><ellipse cx="58" cy="131" rx="6" ry="3.4" fill="#EBA9AE" fill-opacity=".7"/><ellipse cx="102" cy="131" rx="6" ry="3.4" fill="#EBA9AE" fill-opacity=".7"/>
<g class="eyes-open"><circle cx="68" cy="123" r="3.6" fill="${INK}"/><circle cx="92" cy="123" r="3.6" fill="${INK}"/><circle cx="69.2" cy="121.8" r="1.2" fill="#fff"/><circle cx="93.2" cy="121.8" r="1.2" fill="#fff"/></g>
<path class="eyes-shut" d="M63.5 123q4.5 4.5 9 0M87.5 123q4.5 4.5 9 0" fill="none" stroke="${INK}" stroke-width="2.4" stroke-linecap="round"/>
<path class="smile" d="M75 131q5 5 10 0" fill="none" stroke="${INK}" stroke-width="2.4" stroke-linecap="round"/>
<path class="eyes-glad" d="M63.5 125q4.5-6 9 0M87.5 125q4.5-6 9 0" fill="none" stroke="${INK}" stroke-width="2.4" stroke-linecap="round"/>
<g class="grin"><path d="M71 130q9 13 18 0z" fill="${INK}" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/><ellipse cx="80" cy="134" rx="4" ry="2" fill="#EBA9AE"/></g></g>
<g class="steam" fill="none" stroke="#b9a79b" stroke-width="3" stroke-linecap="round"><path class="st s1" d="M64 90c-7-9 7-13 0-24"/><path class="st s2" d="M80 88c-7-9 7-13 0-26"/><path class="st s3" d="M96 90c-7-9 7-13 0-22"/></g>
</g>
<use href="#bow" x="20" y="132" width="32" height="22" transform="rotate(-14 36 143)"/>${heart(34, 92, 1)}${heart(126, 82, 2)}</svg>`;
// a click cheers up whoever is on the page: a happy face, a soft bounce and two hearts.
// A data attribute, because paintScene rewrites the box's class while the timer runs.
const patTimers = new Map();
function pat(box) {
  clearTimeout(patTimers.get(box));
  delete box.dataset.glad;
  void box.offsetWidth; // so another pat starts the bounce again
  box.dataset.glad = '';
  patTimers.set(box, setTimeout(() => delete box.dataset.glad, 1400));
}
for (const box of [$('buddy'), $('roomScene'), $('pal')]) box.onclick = (e) => { if (e.target.closest('svg')) pat(box); };
let sceneKind = '', sceneParts = {};
function paintScene() {
  const box = $('roomScene'), rest = resting(), started = began();
  const done = bloomed && !started;
  const kind = rest && !done ? 'cup' : 'candle';
  if (kind !== sceneKind) {
    box.innerHTML = kind === 'cup' ? CUP : CANDLE;
    sceneKind = kind;
    sceneParts = { body: box.querySelector('.c-body'), top: box.querySelector('.c-top') };
  }
  $('timerCard').classList.toggle('has-light', !!tick && kind === 'candle');
  box.className = `scene ${kind}${tick ? ' lit' : ''}${started && !tick && !done ? ' dim' : ''}${done ? ' out' : ''}`;
  if (kind === 'candle') {
    const p = done ? 1 : progress(), h = 104 - 70 * p, y = 146 - h; // burns down, but never below the face
    sceneParts.body.setAttribute('y', y.toFixed(2));
    sceneParts.body.setAttribute('height', h.toFixed(2));
    sceneParts.top.setAttribute('transform', `translate(0 ${y.toFixed(2)})`);
  }
  $('roomCap').textContent = done ? (rest ? 'Burnt all the way down. Tea next.' : 'Burnt all the way down.')
    : rest ? (tick ? 'Sip it slowly.' : 'Time for a cup of tea.')
    : !started ? (up ? 'Light it when you’re ready.' : 'Press start to light the candle.')
    : !tick ? 'Paused. The flame waits.'
    : ['Just lit.', 'Burning steadily.', 'Halfway down.', 'Nearly out.'][growth()];
}

const studyDays = () => Object.values(F.days).filter((d) => d.sessions).length;
const earned = () => Object.keys(OUTFITS).filter((k) => studyDays() >= OUTFITS[k].days);
if (!Array.isArray(S.bare)) S.bare = []; // earned things you've chosen to take off
const wearing = () => earned().filter((k) => !S.bare.includes(k));
function paintWardrobe() {
  const have = earned(), on = wearing();
  $('wardrobe').replaceChildren(...Object.entries(OUTFITS).map(([k, o]) => {
    const got = have.includes(k), left = o.days - studyDays();
    const b = el('button', {
      type: 'button', disabled: !got,
      title: got ? `${on.includes(k) ? 'Take off' : 'Wear'} the ${k}` : `${k}: ${left} more study ${left === 1 ? 'day' : 'days'}`,
      onclick() {
        S.bare = S.bare.includes(k) ? S.bare.filter((x) => x !== k) : [...S.bare, k];
        saveSettings();
        paintOutfits();
        pat($('buddy'));
      },
    });
    b.setAttribute('aria-label', b.title);
    b.setAttribute('aria-pressed', String(on.includes(k)));
    // each icon is the item itself, cropped out of the seedling's drawing
    const view = { bow: '50 72 40 36', glasses: '64 101 72 40', hat: '98 62 64 48' }[k];
    b.innerHTML = `<svg viewBox="${view}" aria-hidden="true">${o.art}</svg><small>${got ? k : `${o.days} days`}</small>`;
    return b;
  }));
}
function paintOutfits() { paintWardrobe(); paintBuddy(); paintGoals(); }

let shownLook = '';
function paintBuddy() {
  const stage = growth(), rest = resting();
  const face = stage === 4 ? 'happy' : rest || (!tick && !began()) ? 'sleep' : 'awake';
  const wear = wearing();
  const look = `${stage}${face}${wear}`;
  if (look !== shownLook) {
    const grew = shownLook && stage > +shownLook[0];
    $('buddy').innerHTML = plantSVG(stage, face, wear);
    if (grew) { $('buddy').classList.remove('pop'); void $('buddy').offsetWidth; $('buddy').classList.add('pop'); }
    shownLook = look;
  }
  $('pCap').textContent = stage === 4 ? 'In bloom. Pressed in your garden.'
    : rest ? (tick ? 'Rest your eyes for a bit.' : 'Five minutes to rest.')
    : !began() ? (up ? 'Press start to plant a new seed.' : `Stay for all ${minutes}m and it blooms.`)
    : !tick ? 'Paused. It will wait for you.'
    : ['Settling in.', 'A little sprout.', 'Growing leaves.', 'A bud is forming.'][stage];
}
function paintTimer() {
  const text = clock(secondsNow()), started = began(), p = progress();
  $('time').textContent = $('pTime').textContent = text;
  $('time').classList.toggle('long', text.length > 5);
  $('pTime').classList.toggle('long', text.length > 5);
  const label = tick ? 'Pause' : started ? 'Resume' : 'Start';
  $('start').textContent = label;
  $('pStartLabel').textContent = label;
  $('pStart').setAttribute('aria-label', label);
  $('pStart').dataset.state = tick ? 'pause' : 'play';
  $('tabTime').textContent = text;
  $('tabTime').hidden = !tick && !started;
  document.title = tick ? `${text} · Nook` : 'Nook';
  for (const b of $('modes').children) b.setAttribute('aria-pressed', String(!up && +b.dataset.min === minutes));
  for (const b of $('presets').children) { b.setAttribute('aria-pressed', String(!up && +b.dataset.min === minutes)); b.disabled = started; }
  for (const b of $('countMode').children) { b.setAttribute('aria-pressed', String((b.dataset.up === '1') === up)); b.disabled = started; }
  $('presets').hidden = up;
  $('pBreak').hidden = up || resting() || started;
  $('pReset').hidden = $('reset').hidden = !started;
  $('pFinish').hidden = !(up && started);
  for (const box of [$('pomo'), $('timerCard')]) { box.classList.toggle('rest', resting()); box.classList.toggle('running', !!tick); }
  for (const arc of [$('arc'), $('roomArc')]) {
    arc.style.strokeDashoffset = String(up ? 100 * (1 - p) : 100 * p);
    arc.style.opacity = (up ? p === 0 : p >= 1) ? '0' : '1';
  }
  paintScene();
  paintBuddy();
}
function stop() { clearInterval(tick); tick = null; }

/* minutes of focus per day, kept in their own key so nothing older changes */
const FKEY = 'nook.focus.v1';
const F = store.get(FKEY, null)?.days ? store.get(FKEY, null) : { days: {} };
function paintTally() {
  paintHours();
  const d = F.days[dayKey()];
  const flowers = d?.flowers || [];
  $('roomGarden').replaceChildren(...flowers.slice(-12).map((f, i) => {
    const s = el('span', { className: 'bloom', title: `${f.subject} · ${f.min} min` });
    s.innerHTML = flowerSVG(f.min, dotFor(f.subject));
    s.style.transform = `rotate(${gardenSeed(i)}deg)`;
    return s;
  }));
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
  (d.flowers = d.flowers || []).push({ min, subject: S.subject, at: Date.now() });
  store.set(FKEY, F);
  paintTally();
  paintWardrobe();
  paintGoals();
}

// a tiny sleepy bean for pages with nothing on them yet
const sleepyBean = () => {
  const s = el('span', { className: 'bean' });
  s.setAttribute('aria-hidden', 'true');
  s.innerHTML = `<svg viewBox="0 0 30 26"><path d="M15 2c8 0 13 5 13 11s-5 11-13 11S2 19 2 13 7 2 15 2z" fill="#F4D3D1" stroke="#E3B2B6" stroke-width="1.400"/><path d="M9 12q2 2 4 0M17 12q2 2 4 0M13.500 16q1.500 1.500 3 0" fill="none" stroke="${INK}" stroke-width="1.300" stroke-linecap="round"/><ellipse cx="7" cy="16" rx="2" ry="1.200" fill="#EBA9AE" fill-opacity=".7"/><ellipse cx="23" cy="16" rx="2" ry="1.200" fill="#EBA9AE" fill-opacity=".7"/></svg>`;
  return s;
};

// how studying went: one face a day, shown on that day in the month
const line = (d) => `<path d="${d}" fill="none" stroke="#594038" stroke-width="1.700" stroke-linecap="round"/>`;
const dots = '<circle cx="8.500" cy="10.500" r="1.500" fill="#594038"/><circle cx="15.500" cy="10.500" r="1.500" fill="#594038"/>';
const MOODS = {
  great: ['#f6d98b', line('M7 11q1.500-2.500 3 0M14 11q1.500-2.500 3 0') + '<path d="M7.500 14h9q-4.500 7-9 0z" fill="#594038"/>'],
  good: ['#f4c3c6', dots + line('M8.500 14.500q3.500 3.500 7 0')],
  okay: ['#cfdfb8', dots + line('M9 15.500h6')],
  tired: ['#d9cde9', line('M7 10.500q1.500 1.500 3 0M14 10.500q1.500 1.500 3 0') + '<circle cx="12" cy="15.500" r="1.800" fill="#594038"/>'],
  hard: ['#c4d4ea', dots + line('M8.500 17q3.500-3.500 7 0')],
};
const moodSVG = (k) => `<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.500" fill="${MOODS[k][0]}" stroke="#594038" stroke-opacity=".35"/>${MOODS[k][1]}</svg>`;
for (const k of Object.keys(MOODS)) {
  const b = el('button', { type: 'button', onclick() {
    const d = F.days[dayKey()] || (F.days[dayKey()] = { sessions: 0, minutes: 0 });
    if (d.mood === k) delete d.mood; else d.mood = k; // a second click takes it back
    store.set(FKEY, F);
    paintHours();
  } });
  b.dataset.mood = k;
  b.innerHTML = `${moodSVG(k)}<small>${k}</small>`;
  $('moods').append(b);
}

/* ---------- your hours: a day, week, month or year, for one subject or all of them ---------- */
const view = { r: 'week', off: 0, sub: 'all' };
const at12 = (d) => { const x = new Date(d); x.setHours(12, 0, 0, 0); return x; };
const addDays = (d, n) => { const x = at12(d); x.setDate(x.getDate() + n); return x; };
const dm = (d) => d.toLocaleDateString([], { month: 'short', day: 'numeric' });
function periodOf(r, off) {
  const now = at12(new Date());
  if (r === 'day') { const d = addDays(now, -off); return { from: d, to: addDays(d, 1), label: off === 0 ? 'Today' : off === 1 ? 'Yesterday' : d.toLocaleDateString([], { weekday: 'short', month: 'short', day: 'numeric' }) }; }
  if (r === 'week') {
    const start = addDays(now, -((now.getDay() + 6) % 7) - 7 * off), end = addDays(start, 6);
    return { from: start, to: addDays(start, 7), label: `${dm(start)} – ${start.getMonth() === end.getMonth() ? end.getDate() : dm(end)}` };
  }
  if (r === 'month') { const d = new Date(now.getFullYear(), now.getMonth() - off, 1, 12); return { from: d, to: new Date(d.getFullYear(), d.getMonth() + 1, 1, 12), label: d.toLocaleDateString([], { month: 'long', year: 'numeric' }) }; }
  const y = now.getFullYear() - off;
  return { from: new Date(y, 0, 1, 12), to: new Date(y + 1, 0, 1, 12), label: String(y) };
}
const minutesOf = (day) => (!day ? 0 : view.sub === 'all' ? day.minutes || 0 : day.subjects?.[view.sub] || 0);
const shortHours = (m) => (m >= 60 ? `${Math.round(m / 6) / 10}h` : String(m));
const tiny = (m) => (m < 60 ? `${m}m` : m % 60 ? `${Math.floor(m / 60)}h ${m % 60}m` : `${m / 60}h`);
// a calendar sticker for each day you studied. Picked from the date, so a day keeps the one it got
const STRAWBERRY = '<path d="M12 22C6 20 2.500 14 3.500 10c1-4 5.500-4 8.500-2 3-2 7.500-2 8.500 2 1 4-2.500 10-8.500 12z" fill="#dd7f86"/><path d="M12 8.500L6.500 6l4-.5L12 2l1.500 3.500 4 .5z" fill="#8fa274"/><g fill="#fbe3b5"><circle cx="8" cy="12" r=".9"/><circle cx="12" cy="14" r=".9"/><circle cx="16" cy="12" r=".9"/><circle cx="10" cy="17.500" r=".9"/><circle cx="14" cy="17.500" r=".9"/></g>';
const DAISY = (c) => [0, 72, 144, 216, 288].map((a) => `<ellipse cx="12" cy="6.500" rx="4.200" ry="5.500" transform="rotate(${a} 12 12)" fill="${c}"/>`).join('') + '<circle cx="12" cy="12" r="3.400" fill="#f3d488"/>';
function stickerFor(d) {
  const n = d.getDate() + d.getMonth();
  const s = el('span', { className: 'sticker-day' });
  s.setAttribute('aria-hidden', 'true');
  s.innerHTML = `<svg viewBox="0 0 24 24">${n % 2 ? STRAWBERRY : DAISY(n % 4 ? '#d99aa4' : '#b4a1c8')}</svg>`;
  s.style.rotate = `${gardenSeed(d.getDate())}deg`;
  return s;
}
function paintHours() {
  for (const b of $('moods').querySelectorAll('button')) b.setAttribute('aria-pressed', String(F.days[dayKey()]?.mood === b.dataset.mood));
  const { from, to, label } = periodOf(view.r, view.off);
  for (const b of $('range').children) b.setAttribute('aria-pressed', String(b.dataset.r === view.r));
  $('perLabel').textContent = label;
  $('perNext').disabled = view.off === 0;
  $('chips').replaceChildren(...['all', ...subjects()].map((name) => {
    const b = el('button', { type: 'button', textContent: name === 'all' ? 'All' : name, onclick() { view.sub = name; paintHours(); } });
    b.setAttribute('aria-pressed', String(name === view.sub));
    if (name !== 'all') b.style.setProperty('--dot', dotFor(name));
    return b;
  }));
  if (view.sub !== 'all' && !subjects().includes(view.sub)) view.sub = 'all';

  const days = [];
  for (let d = at12(from); d < to; d = addDays(d, 1)) days.push(d);
  const buckets = view.r === 'year'
    ? Array.from({ length: 12 }, (_, m) => ({ label: 'JFMAMJJASOND'[m], m: days.filter((d) => d.getMonth() === m).reduce((a, d) => a + minutesOf(F.days[dayKey(d)]), 0), now: view.off === 0 && new Date().getMonth() === m }))
    : days.map((d) => ({ label: view.r === 'week' ? 'mtwtfss'[(d.getDay() + 6) % 7] : (d.getDate() === 1 || d.getDate() % 5 === 0 ? String(d.getDate()) : ''), m: minutesOf(F.days[dayKey(d)]), now: dayKey(d) === dayKey() }));
  const total = buckets.reduce((a, x) => a + x.m, 0);
  const flowers = days.flatMap((d) => (F.days[dayKey(d)]?.flowers || []).filter((f) => view.sub === 'all' || f.subject === view.sub));
  const names = { day: ['today', 'yesterday'], week: ['this week', 'last week'], month: ['this month', 'last month'], year: ['this year', 'last year'] }[view.r];
  const when = view.off < 2 ? names[view.off] : `in ${label}`;
  const sessions = days.reduce((a, d) => { const x = F.days[dayKey(d)]; return a + (view.sub === 'all' ? x?.sessions || 0 : (x?.flowers || []).filter((f) => f.subject === view.sub).length); }, 0);
  $('focusStats').textContent = total ? `${hm(total)} ${when}${sessions ? `, ${plural(sessions, 'session')}` : ''}.` : `Nothing logged ${when}.`;

  const chart = $('focusChart'), list = $('daySessions');
  chart.hidden = view.r === 'day';
  list.hidden = view.r !== 'day' || !flowers.length;
  if (view.r === 'day') {
    list.replaceChildren(...flowers.slice().sort((a, b) => a.at - b.at).map((f) => {
      const li = el('li', {}, el('span', { className: 'at', textContent: new Date(f.at).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }) }), el('span', { className: 'fl' }), el('b', { textContent: f.subject }), el('span', { textContent: `${f.min} min` }));
      li.querySelector('.fl').innerHTML = flowerSVG(f.min, dotFor(f.subject));
      return li;
    }));
  }
  chart.classList.toggle('cal', view.r === 'month');
  chart.hidden = view.r === 'day' || (view.r !== 'month' && !total);
  if (view.r === 'month') {
    // a month reads best as a calendar: each studied day is shaded and says how long
    chart.style.gridTemplateColumns = '';
    chart.replaceChildren(
      ...[...'mtwtfss'].map((c) => el('span', { className: 'dow', textContent: c })),
      ...Array.from({ length: (from.getDay() + 6) % 7 }, () => el('span')),
      ...days.map((d, i) => {
        const { m, now } = buckets[i];
        const cell = el('div', { className: `cell${m ? ` on l${m < 30 ? 1 : m < 90 ? 2 : 3}` : ''}${now ? ' now' : ''}`, title: `${dm(d)}: ${m ? hm(m) : 'nothing logged'}` }, el('span', { textContent: d.getDate() }));
        if (m) cell.append(stickerFor(d), el('b', { textContent: tiny(m) }));
        const mood = F.days[dayKey(d)]?.mood;
        if (MOODS[mood]) {
          const face = el('span', { className: `mood${m ? '' : ' alone'}` });
          face.innerHTML = moodSVG(mood);
          cell.append(face);
          cell.title += `, felt ${mood}`;
        }
        return cell;
      }),
    );
    chart.setAttribute('aria-label', `Minutes focused ${when}: ${total}`);
  } else if (view.r !== 'day') {
    const top = Math.max(view.r === 'year' ? 60 : 30, ...buckets.map((x) => x.m));
    chart.style.gridTemplateColumns = `repeat(${buckets.length}, minmax(0, 1fr))`;
    chart.classList.toggle('dense', buckets.length > 12);
    chart.replaceChildren(...buckets.map((x) => {
      const bar = el('i');
      bar.style.height = `${Math.round((100 * x.m) / top)}%`;
      bar.hidden = !x.m;
      return el('div', { className: x.now ? 'day now' : 'day' }, el('small', { textContent: x.m ? tiny(x.m) : '' }), el('div', { className: 'col' }, bar), el('span', { textContent: x.label }));
    }));
    chart.setAttribute('aria-label', `Minutes focused ${when}: ${total}`);
  }

  $('chartKey').textContent = !total || view.r === 'day' ? '' : view.r === 'month' ? 'A sticker marks each day you studied.' : `Each bar is one ${view.r === 'year' ? 'month' : 'day'}. Taller means more time.`;
  $('gardenKey').hidden = !flowers.length;

  const cap = 120, shown = flowers.slice(-cap);
  $('garden').replaceChildren(...(flowers.length
    ? [...shown.map((f, i) => {
      const s = el('span', { className: 'bloom', title: `${f.subject} · ${f.min} min · ${dm(new Date(f.at))}` });
      s.innerHTML = flowerSVG(f.min, dotFor(f.subject));
      s.firstElementChild.style.transform = `rotate(${gardenSeed(i)}deg)`;
      s.append(el('small', { textContent: `${f.min}m` }));
      return s;
    }), ...(flowers.length > cap ? [el('p', { className: 'empty', textContent: `and ${flowers.length - cap} more` })] : [])]
    : [el('p', { className: 'empty' }, sleepyBean(), 'Nothing pressed here yet.')]));
}
$('range').onclick = (e) => { const b = e.target.closest('button'); if (b) { view.r = b.dataset.r; view.off = 0; paintHours(); } };
$('perPrev').onclick = () => { view.off += 1; paintHours(); };
$('perNext').onclick = () => { view.off = Math.max(0, view.off - 1); paintHours(); };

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
// a few petals drift down when a focus session is finished. If you're on another tab, they wait for you
function petals() {
  if (S.reduce || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (document.hidden) { document.addEventListener('visibilitychange', petals, { once: true }); return; }
  const rain = el('div', { className: 'petals' });
  rain.setAttribute('aria-hidden', 'true');
  const between = (a, b) => a + Math.random() * (b - a);
  for (let i = 0; i < 18; i++) {
    const p = el('i');
    // spread across the width, each with its own size, sway, spin and start
    p.style.cssText = `left:${(i + Math.random()) * (100 / 18)}%;--size:${between(11, 19)}px;--sway:${between(-70, 70)}px;--spin:${between(-300, 300)}deg;--time:${between(2.2, 3)}s;--wait:${between(0, .6)}s`;
    rain.append(p);
  }
  document.body.append(rain);
  setTimeout(() => rain.remove(), 3700);
}
function step() {
  if (up) { elapsed = (Date.now() - beganAt) / 1000; paintTimer(); return; }
  left = Math.max(0, (endAt - Date.now()) / 1000);
  if (!left) {
    stop();
    const rest = minutes === 5;
    if (!rest) { logFocus(minutes); bloomed = true; petals(); }
    chime();
    $('timerMsg').textContent = rest ? 'Break’s over.' : `${minutes} min of ${S.subject} done. Break next.`;
    minutes = rest ? lastFocus : 5;
    left = minutes * 60;
  }
  paintTimer();
}
function resetTimer() { stop(); left = minutes * 60; elapsed = 0; bloomed = false; $('timerMsg').textContent = ''; paintTimer(); }
function toggleTimer() {
  if (tick) { step(); stop(); } else {
    bloomed = false;
    if (up) beganAt = Date.now() - elapsed * 1000; else endAt = Date.now() + left * 1000;
    tick = setInterval(step, 250);
    $('timerMsg').textContent = '';
  }
  paintTimer();
}
// count up has no end of its own: finishing it presses a flower for the minutes you stayed
function finishCountUp() {
  step(); stop();
  const min = Math.floor(elapsed / 60);
  elapsed = 0;
  bloomed = false;
  if (min >= 1) { logFocus(min); bloomed = true; $('timerMsg').textContent = `${min} min of ${S.subject} done.`; chime(); petals(); }
  paintTimer();
}
$('start').onclick = $('pStart').onclick = toggleTimer;
$('reset').onclick = $('pReset').onclick = resetTimer;
$('pFinish').onclick = finishCountUp;
$('pBreak').onclick = () => { minutes = 5; resetTimer(); };
// Space starts or pauses the timer, unless you are typing or on a button
const typing = (t) => t.closest('input, textarea, select, button, [contenteditable="true"], dialog');
document.addEventListener('keydown', (e) => {
  if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || typing(e.target)) return;
  if (e.code === 'Space' && (!$('timerCard').closest('[hidden]') || !$('pomo').closest('[hidden]'))) { e.preventDefault(); toggleTimer(); }
});
$('modes').onclick = (e) => {
  const b = e.target.closest('button');
  if (!b) return;
  minutes = +b.dataset.min;
  if (minutes !== 5) lastFocus = minutes;
  if (up) { up = false; S.countUp = false; saveSettings(); }
  resetTimer();
};
$('presets').onclick = (e) => { const b = e.target.closest('button'); if (b && !b.disabled) { minutes = lastFocus = +b.dataset.min; resetTimer(); } };
$('countMode').onclick = (e) => { const b = e.target.closest('button'); if (b && !b.disabled) { up = b.dataset.up === '1'; S.countUp = up; saveSettings(); resetTimer(); } };
for (const [i, b] of [...$('presets').children].entries()) b.querySelector('.ico').innerHTML = plantSVG(i + 1, 'awake');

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
  $('pomo').style.setProperty('--dot', dotFor(S.subject));
  $('timerCard').style.setProperty('--dot', dotFor(S.subject));
  paintHours();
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
// a planner stamp for each ticked goal: hearts and bows, each pressed a little askew
const STAMPS = {
  heart: '<path d="M20 29C9 22 9 13 15 12c3 0 4 2 5 4 1-2 2-4 5-4 6 1 6 10-5 17z" fill="currentColor"/>',
  bow: '<use href="#stampBow" x="7" y="10" width="26" height="21"/>',
};
function stampOf(g, i) {
  const s = el('span', { className: `stamp${g.id === justStamped ? ' fresh' : ''}` });
  s.setAttribute('aria-hidden', 'true'); // the ticked box already says it's done
  s.innerHTML = `<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="20" cy="20" r="14.5" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="1.5 3"/>${STAMPS[g.stamp] || STAMPS[i % 2 ? 'bow' : 'heart']}</svg>`;
  s.style.rotate = `${gardenSeed(i + 1)}deg`;
  return s;
}
let justStamped = '';
// the seedling by your goals: asleep on an empty list, growing as you tick, in bloom when all are done
let palLook = '', palQuiet = 0;
function paintPal(done, n) {
  const all = n > 0 && done === n;
  const stage = !n ? 1 : all ? 4 : 1 + Math.floor((2 * done) / n) + (done ? 1 : 0);
  const face = !n ? 'sleep' : all ? 'happy' : 'awake';
  const wear = wearing();
  const look = `${Math.min(stage, all ? 4 : 3)}${face}${wear}`;
  if (look === palLook) return;
  palLook = look;
  $('palArt').innerHTML = plantSVG(+look[0], face, wear);
}
const CHEERS = ['Yay!', 'You did it!', 'Nice one!', 'Go you!', 'One down!'];
function cheer(all) {
  clearTimeout(palQuiet);
  $('palSays').textContent = all ? 'All done! So proud!' : CHEERS[Math.floor(Math.random() * CHEERS.length)];
  $('pal').classList.add('says');
  pat($('pal'));
  palQuiet = setTimeout(() => $('pal').classList.remove('says'), all ? 3200 : 1800);
}
function paintGoals() {
  const list = todays(), done = list.filter((g) => g.done).length;
  $('goals').replaceChildren(...list.map((g, i) => {
    const box = el('input', {
      type: 'checkbox', id: `g-${g.id}`, checked: g.done,
      onchange() {
        g.done = box.checked;
        // take turns, so a day's page gets a mix of both
        if (g.done) { g.stamp = list.filter((x) => x.done).length % 2 ? 'heart' : 'bow'; justStamped = g.id; }
        saveGoals();
        justStamped = '';
        if (g.done) cheer(list.every((x) => x.done));
        if (list.every((x) => x.done)) $('goalMsg').textContent = 'All done for today.';
      },
    });
    const remove = el('button', { type: 'button', className: 'x', textContent: '×', onclick() { list.splice(list.indexOf(g), 1); saveGoals(); } });
    remove.setAttribute('aria-label', `Remove ${g.text}`);
    return el('li', {}, box, el('label', { htmlFor: box.id, textContent: g.text }), ...(g.done ? [stampOf(g, i)] : []), remove);
  }));
  $('count').textContent = list.length ? `${done} of ${list.length} done` : '';
  $('suggest').replaceChildren(...SUGGEST.filter((t) => !list.some((g) => g.text.toLowerCase() === t.toLowerCase())).slice(0, 3)
    .map((t) => el('button', { type: 'button', textContent: `+ ${t}`, onclick: () => addGoal(t) })));
  $('carry').disabled = !unfinished().length;
  paintPal(done, list.length);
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
        el('ul', {}, ...G.days[k].map((g, i) => el('li', { className: g.done ? 'done' : '' }, el('span', { textContent: g.text }), ...(g.done ? [stampOf(g, i)] : [])))));
    })
    : [el('p', { className: 'empty' }, sleepyBean(), 'No earlier days yet.')]));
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
  paintStickers();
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
  if (last.title || last.text || last.photos?.length || last.doc || last.stickers?.length) N.pages.push(blank());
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
  if (N.pages.length === 1) Object.assign(p, { title: '', text: '', photos: [], stickers: [], doc: undefined }); else N.pages.splice(N.cur, 1);
  turnTo(Math.min(N.cur, N.pages.length - 1));
};

/* ---------- stickers on a note: drag from the tray, move them about, drag off the page to peel away ---------- */
const ART = {
  bow: '<use href="#bow" x="2" y="8" width="40" height="28"/>',
  cherry: '<path d="M14 28C17 16 23 10 32 6M30 30C30 20 31 13 32 6" fill="none" stroke="#7f9268" stroke-width="2.2" stroke-linecap="round"/><path d="M32 7c-6-5-13-3-15 1 5 4 11 3 15-1z" fill="#a9b596"/><circle cx="13" cy="31" r="8.5" fill="#cf6370"/><circle cx="30" cy="33" r="8.5" fill="#dd7f86"/><circle cx="10" cy="28" r="2.2" fill="#fff" opacity=".7"/><circle cx="27" cy="30" r="2.2" fill="#fff" opacity=".7"/>',
  cloud: '<path d="M11 34c-10 0-10-13 0-13 0-12 16-15 20-5 12-4 15 18 2 18z" fill="#cfdcec" stroke="#a9bbd3" stroke-width="1.4"/><circle cx="17" cy="25" r="1.6" fill="#594038"/><circle cx="28" cy="25" r="1.6" fill="#594038"/><path d="M20 28q2.500 2.500 5 0" fill="none" stroke="#594038" stroke-width="1.4" stroke-linecap="round"/>',
  star: '<path d="M22 5l5 10.500 11.500 1.500-8.500 8 2 11.500-10-5.800-10 5.800 2-11.500-8.500-8L17 15.500z" fill="#f3d488" stroke="#d9ad55" stroke-width="1.6" stroke-linejoin="round"/>',
};
const stickerSVG = (k) => `<svg viewBox="0 0 44 44" aria-hidden="true">${ART[k] || ART.star}</svg>`;
const clamp01 = (n) => Math.min(1, Math.max(0, n));
const MOST = 40;

function saveStickers() { noteStatus(store.set(NKEY, N)); paintStickers(); }
// x is a share of the page width, so a narrower screen keeps the layout; y is pixels down, to stay by its line
function addSticker(k, x, y) {
  const list = (N.pages[N.cur].stickers ||= []);
  if (list.length >= MOST) { $('photoMsg').textContent = 'This page is full of stickers. Drag one off to add another.'; return; }
  list.push({ id: uid(), k, x, y, r: Math.round(Math.random() * 24 - 12), fresh: true });
  saveStickers();
  delete list[list.length - 1].fresh;
  store.set(NKEY, N);
}
function paintStickers() {
  const list = N.pages[N.cur].stickers || [];
  $('stuck').replaceChildren(...list.map((s) => {
    const b = el('button', { type: 'button', className: `peel${s.fresh ? ' fresh' : ''}` });
    b.setAttribute('aria-label', `${s.k} sticker. Arrow keys move it, Delete removes it.`);
    b.innerHTML = stickerSVG(s.k);
    b.style.left = `calc((100% - 46px) * ${s.x})`;
    b.style.top = `min(${s.y}px, 100% - 46px)`;
    b.style.rotate = `${s.r}deg`;
    b.onpointerdown = (e) => drag(e, b, s.k, s);
    b.onkeydown = (e) => {
      const step = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
      const i = list.indexOf(s);
      if (e.key === 'Delete' || e.key === 'Backspace') list.splice(i, 1);
      else if (step && !e.altKey) { s.x = clamp01(s.x + step[0] * .02); s.y = Math.max(0, s.y + step[1] * 8); } else return;
      e.preventDefault();
      saveStickers();
      $('stuck').children[i]?.focus();
    };
    return b;
  }));
}
// one drag for both: a new sticker from the tray (no `placed`), or one already on the page
function drag(e, source, k, placed) {
  if (e.button) return;
  e.preventDefault();
  const page = N.pages[N.cur], box = source.getBoundingClientRect(), from = { x: e.clientX, y: e.clientY };
  const grab = placed ? { x: e.clientX - (box.left + box.width / 2), y: e.clientY - (box.top + box.height / 2) } : { x: 0, y: 0 };
  let ghost = null;
  const move = (ev) => {
    if (!ghost) {
      if (Math.hypot(ev.clientX - from.x, ev.clientY - from.y) < 5) return;
      ghost = el('div', { className: 'peel ghost' });
      ghost.innerHTML = stickerSVG(k);
      document.body.append(ghost);
      if (placed) source.style.visibility = 'hidden';
    }
    ghost.style.left = `${ev.clientX - grab.x - 23}px`;
    ghost.style.top = `${ev.clientY - grab.y - 23}px`;
  };
  const end = (ev) => {
    removeEventListener('pointermove', move);
    removeEventListener('pointerup', end);
    removeEventListener('pointercancel', end);
    ghost?.remove();
    source.style.visibility = '';
    if (ev.type === 'pointercancel' || N.pages[N.cur] !== page) return;
    const area = $('stuck').getBoundingClientRect();
    if (!ghost) { if (!placed) tapSticker(k); else source.focus(); return; }
    const cx = ev.clientX - grab.x, cy = ev.clientY - grab.y;
    const on = cx >= area.left && cx <= area.right && cy >= area.top && cy <= area.bottom;
    const x = clamp01((cx - area.left - 23) / (area.width - 46));
    const y = Math.round(Math.min(area.height - 46, Math.max(0, cy - area.top - 23)));
    if (!placed) { if (on) addSticker(k, x, y); return; }
    if (on) { Object.assign(placed, { x, y }); page.stickers.push(...page.stickers.splice(page.stickers.indexOf(placed), 1)); } // last moved sits on top
    else page.stickers.splice(page.stickers.indexOf(placed), 1);
    saveStickers();
  };
  addEventListener('pointermove', move);
  addEventListener('pointerup', end);
  addEventListener('pointercancel', end);
}
// a plain click (or Enter) puts one near the top right, stepping along so they don't pile up
function tapSticker(k) {
  const n = (N.pages[N.cur].stickers || []).length;
  addSticker(k, 1 - (n % 6) * .11, 60 + Math.floor(n / 6) * 48);
}
for (const k of Object.keys(ART)) {
  const b = el('button', { type: 'button', title: `${k}: drag onto your note` });
  b.setAttribute('aria-label', `Add a ${k} sticker`);
  b.innerHTML = stickerSVG(k);
  b.onpointerdown = (e) => drag(e, b, k);
  b.onclick = (e) => { if (!e.detail) tapSticker(k); }; // keyboard only; pointers are handled by drag
  $('tray').append(b);
}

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
  const theme = S.theme || 'strawberry';
  document.documentElement.dataset.theme = theme;
  for (const b of $('setTheme').children) b.setAttribute('aria-pressed', String(b.dataset.theme === theme));
}
$('setTheme').onclick = (e) => {
  const b = e.target.closest('button');
  if (b) { S.theme = b.dataset.theme; saveSettings(); paintSettings(); }
};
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
/* ---------- backup and restore ---------- */
// the password and this tab's unlocked flag stay with the browser, so a backup never carries a lock with it
const KEEP_OUT = [AKEY, OPEN];
async function makeBackup() {
  const data = {};
  for (const k of Object.keys(localStorage)) if (k.startsWith('nook.') && !KEEP_OUT.includes(k)) data[k] = localStorage.getItem(k);
  let photos = {};
  try { photos = await allPhotos(); } catch { throw new Error('photos'); }
  return { app: 'nook', version: 1, saved: new Date().toISOString(), data, photos };
}
$('backup').onclick = async () => {
  $('dataMsg').textContent = 'Packing it up…';
  try {
    const blob = new Blob([JSON.stringify(await makeBackup())], { type: 'application/json' });
    const filename = `nook-backup-${dayKey()}.json`;
    const downloads = await claudeDownloads;
    if (downloads) await downloads.save({ filename, data: blob });
    else {
      const a = el('a', { href: URL.createObjectURL(blob), download: filename });
      document.body.append(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    }
    $('dataMsg').textContent = `Saved ${filename}. Keep it somewhere safe.`;
  } catch (e) {
    $('dataMsg').textContent = e.code === 'declined' ? 'Backup cancelled.' : e.message === 'photos' ? 'This browser would not give up your photos, so nothing was saved.' : 'The backup could not be saved here.';
  }
};
let restoreArmed = false;
$('restore').onclick = () => {
  if (!restoreArmed) {
    restoreArmed = true;
    $('restore').textContent = 'This replaces what’s here. Click again';
    setTimeout(() => { restoreArmed = false; $('restore').textContent = 'Restore from backup'; }, 4000);
    return;
  }
  restoreArmed = false;
  $('restore').textContent = 'Restore from backup';
  $('restoreInput').click();
};
$('restoreInput').onchange = async () => {
  const file = $('restoreInput').files[0];
  $('restoreInput').value = '';
  if (!file) return;
  try {
    const b = JSON.parse(await file.text());
    if (b?.app !== 'nook' || b.version !== 1 || typeof b.data !== 'object' || !b.data) throw new Error('shape');
    const keys = Object.keys(b.data);
    // check everything before touching anything, so a bad file changes nothing
    for (const k of keys) { if (!k.startsWith('nook.') || KEEP_OUT.includes(k)) throw new Error('shape'); JSON.parse(b.data[k]); }
    const photos = b.photos && typeof b.photos === 'object' ? b.photos : {};
    for (const u of Object.values(photos)) if (typeof u !== 'string' || !u.startsWith('data:image/')) throw new Error('shape');
    $('dataMsg').textContent = 'Restoring…';
    await replacePhotos(photos);
    for (const k of Object.keys(localStorage)) if (k.startsWith('nook.') && !KEEP_OUT.includes(k)) localStorage.removeItem(k);
    for (const k of keys) localStorage.setItem(k, b.data[k]);
    location.reload();
  } catch (e) {
    $('dataMsg').textContent = e.message === 'shape' || e instanceof SyntaxError ? 'That doesn’t look like a Nook backup, so nothing was changed.' : 'The restore failed part-way. Try again with the same file.';
  }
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
  // one subject picker, kept in whichever timer is showing
  $(current === 'timer' ? 'pomoSubject' : 'roomSubject').append($('subjectWrap'));
  if (current === 'goals') {
    const target = $('goalsCard');
    target.scrollIntoView({ block: 'nearest' });
    target.classList.remove('flash');
    void target.offsetWidth;
    target.classList.add('flash');
    $('goal').focus({ preventScroll: true });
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
document.addEventListener('visibilitychange', () => { if (!document.hidden) { today(); paintGoals(); paintTally(); paintLetterBtn(); } });

/* ---------- the Monday letter ---------- */
const LKEY = 'nook.letter.v1';
const Lread = store.get(LKEY, null) || {};
function letterFor(now = new Date()) {
  const monday = mondayOf(now), days = weekBefore(monday);
  const s = weekStats(F, G, days), prev = weekStats(F, G, weekBefore(shiftWeek(monday)));
  return { monday, s, ...compose(s, prev, { name: A?.name, monday }) };
}
const shiftWeek = (d) => { const x = new Date(d); x.setDate(x.getDate() - 7); return x; };
// a first-ever week has nothing to write about yet, so the first letter waits for some history
const hasHistory = () => Object.keys(F.days).length > 0 || Object.keys(G.days).length > 0;
function paintLetterBtn() {
  const unread = hasHistory() && Lread.seen !== dayKey(mondayOf());
  $('letterBtn').hidden = !unread;
}
function openLetter() {
  const l = letterFor();
  $('letterArt').innerHTML = plantSVG(l.stage, l.face, wearing());
  $('letterDate').textContent = `Monday ${l.monday.toLocaleDateString([], { month: 'long', day: 'numeric' })}`;
  $('letterBody').replaceChildren(el('p', { className: 'hi', textContent: l.hi }), ...l.p.map((t) => el('p', { textContent: t })), el('p', { className: 'bye', textContent: `with love, ${l.bye}` }));
  $('letterView').showModal();
  Lread.seen = dayKey(mondayOf());
  store.set(LKEY, Lread);
  paintLetterBtn();
}
$('letterBtn').onclick = $('letterOpen').onclick = openLetter;
$('letterClose').onclick = () => $('letterView').close();

today();
initLock();
paintLetterBtn();
paintTimer();
paintTally();
paintGoals();
paintWardrobe();
paintNote();
paintSettings();
show();
