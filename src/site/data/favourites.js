/* Cafés someone has saved, kept in this browser. */
import { cafeBySlug } from './cafes.js';
const KEY = 'nook.favourites.v1';
let saved = null;

function read() {
  if (saved) return saved;
  try { saved = JSON.parse(localStorage.getItem(KEY)); } catch { /* unreadable: start again */ }
  if (!Array.isArray(saved)) saved = [];
  return saved;
}
export const isFavourite = (slug) => read().includes(slug);
export const favouriteCafes = () => read().map(cafeBySlug).filter(Boolean);
/** Save or un-save a café. Returns whether it is now saved. */
export function toggleFavourite(slug) {
  saved = isFavourite(slug) ? read().filter((s) => s !== slug) : [slug, ...read()];
  try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch { /* private window: it lasts until the page closes */ }
  document.dispatchEvent(new CustomEvent('nook:favourites'));
  return isFavourite(slug);
}
// another tab changed it
addEventListener('storage', (e) => { if (e.key === KEY) { saved = null; document.dispatchEvent(new CustomEvent('nook:favourites')); } });
