/* What someone is looking for. The map and the gallery share one copy of this, so they always show the same cafés. */
import { allCafes, nationOf } from './cafes.js';
import { isFavourite } from './favourites.js';

const blank = () => ({ q: '', continent: '', country: '', city: '', atmosphere: [], environment: [], saved: false });
let wanted = blank();
const heard = new Set();

export const filters = () => wanted;
export const setFilters = (change) => { wanted = { ...wanted, ...change }; heard.forEach((f) => f(wanted)); };
export const resetFilters = () => setFilters(blank());
export const onFilters = (f) => { heard.add(f); return () => heard.delete(f); };
/** How many filters are on, not counting the search words. */
export const activeCount = (f = wanted) => [f.continent, f.country, f.city, f.saved].filter(Boolean).length + f.atmosphere.length + f.environment.length;
export const isFiltering = (f = wanted) => Boolean(f.q.trim() || activeCount(f));

/** Lower case, without accents, so "ultimo" finds "Último". */
export const plain = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').replace(/[’']/g, '').toLowerCase().trim();
const about = new Map();
const words = (c) => { if (!about.has(c)) about.set(c, plain([c.name, c.city, c.country, nationOf(c), c.continent, ...c.atmosphere, ...c.environment, ...c.moods].join(' '))); return about.get(c); };

/** Cafés that fit. Several atmospheres widen the search (any of them); the other groups narrow it. */
export function findCafes(f = wanted, cafes = allCafes()) {
  const q = plain(f.q).split(/[\s,]+/).filter(Boolean);
  return cafes.filter((c) => q.every((w) => words(c).includes(w))
    && (!f.continent || c.continent === f.continent) && (!f.country || nationOf(c) === f.country) && (!f.city || c.city === f.city)
    && (!f.atmosphere.length || f.atmosphere.some((a) => c.atmosphere.includes(a)))
    && (!f.environment.length || f.environment.some((e) => c.environment.includes(e)))
    && (!f.saved || isFavourite(c.slug)));
}
/** Choices for the location menus, each narrowed by the one above it. */
export function places(f = wanted) {
  const uniq = (list) => [...new Set(list)].sort((a, b) => a.localeCompare(b)), inContinent = allCafes().filter((c) => !f.continent || c.continent === f.continent);
  return { countries: uniq(inContinent.map(nationOf)), cities: uniq(inContinent.filter((c) => !f.country || nationOf(c) === f.country).map((c) => c.city)) };
}
