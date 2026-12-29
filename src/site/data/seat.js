/* The little corner someone has chosen, kept in this browser for the Study Space:
   nook.seat.v1 = { cafe: slug, seat: id, name, at: milliseconds }. Coming through a café's door is noted in nook.visits.v1,
   which the home page and the passport read (see journey.js). */
const SEAT = 'nook.seat.v1', VISITS = 'nook.visits.v1';
const read = (key) => { try { return JSON.parse(localStorage.getItem(key)); } catch { return null; } };
const write = (key, v) => { try { localStorage.setItem(key, JSON.stringify(v)); } catch { /* private window */ } };
let chosen = null; // so the choice still holds in a private window

export function mySeat(slug) {
  const s = read(SEAT) || chosen;
  return s && typeof s.cafe === 'string' && typeof s.seat === 'string' && (!slug || s.cafe === slug) ? s : null;
}
export function takeSeat(slug, seat) {
  chosen = { cafe: slug, seat: seat.id, name: seat.name, at: Date.now() };
  write(SEAT, chosen);
  document.dispatchEvent(new CustomEvent('nook:seat', { detail: chosen }));
}
export function noteVisit(slug) {
  const old = read(VISITS), list = Array.isArray(old) ? old : [];
  // stepping out and back in is one visit
  if (list.at(-1)?.cafe === slug) list.pop();
  write(VISITS, [...list, { cafe: slug, at: Date.now() }].slice(-200));
}
