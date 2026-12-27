/* What a returning visitor did last, read from what the browser already holds.
   Study sessions come from the journal (nook.focus.v1). Café visits will be written by the virtual cafés, as
   nook.visits.v1 = [{ cafe: slug, at: milliseconds }, …] with the newest last. */
import { cafeBySlug } from './cafes.js';

const read = (key) => { try { return JSON.parse(localStorage.getItem(key)); } catch { return null; } };
const unlocked = () => { try { return sessionStorage.getItem('nook.open') === '1'; } catch { return false; } };

function lastSession() {
  const days = Object.entries(read('nook.focus.v1')?.days || {}).filter(([, d]) => d?.sessions > 0).sort(([a], [b]) => (a < b ? 1 : -1));
  if (!days.length) return null;
  const [key, day] = days[0], last = day.flowers?.at(-1), [y, m, d] = key.split('-').map(Number);
  // days logged by early versions hold only a total
  return last ? { subject: last.subject, minutes: last.min, date: new Date(last.at || new Date(y, m - 1, d)) } : { subject: null, minutes: day.minutes, date: new Date(y, m - 1, d) };
}

export function readJourney() {
  const auth = read('nook.auth.v1');
  // a journal with a password keeps its contents to itself until it is opened in this tab
  const locked = !!auth?.hash && !unlocked();
  const visits = read('nook.visits.v1'), visit = Array.isArray(visits) ? visits.at(-1) : null;
  return { locked, session: locked ? null : lastSession(), cafe: visit ? cafeBySlug(visit.cafe) : null };
}
