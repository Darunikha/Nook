import { esc } from '../lib.js';
import { ATMOSPHERES, ENVIRONMENTS, CONTINENTS } from '../data/cafes.js';
import { filters, setFilters, resetFilters, onFilters, activeCount, isFiltering, findCafes, places } from '../data/search.js';

const GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3.200 11.500c6 .8 12-.4 17.600.3M12 3c-5 5-5 13 0 18 5-5 5-13 0-18M5 6.500c5 1.700 9 1.700 14 0M5 17.600c5-1.700 9-1.700 14 0"/></svg>';
const FRAME = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.500 4.500c6-.4 11 .2 17-.1.300 5-.1 10 .1 15.200-6 .3-11-.2-17 0-.2-5 .2-10-.1-15.100zM4 17c3-3 4-5 6-6 2 1 3 4 5 5 1-1 2-2 3-2l2.500 3"/><circle cx="15.500" cy="8.700" r="1.600"/></svg>';
const chips = (name, list) => `<fieldset><legend>${name === 'atmosphere' ? 'Atmosphere' : 'Seating'}</legend><div class="chips">${list.map((v) => `<label><input type="checkbox" name="${name}" value="${esc(v)}"><span>${esc(v)}</span></label>`).join('')}</div></fieldset>`;

export const Toolbar = () => `<div class="explore-bar wrap">
  <h1>Explore</h1>
  <nav class="views" aria-label="Ways to explore"><a href="#/explore" data-view="map">${GLOBE}<span>World Map</span></a><i></i><a href="#/explore/gallery" data-view="gallery">${FRAME}<span>Café Gallery</span></a></nav>
  <form class="find" role="search">
    <label class="seek"><span class="sr">Search cafés, cities or countries</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.400 15.600c1.700 1.500 3 2.900 5 4.900"/></svg><input type="search" name="q" placeholder="Café, city or country" autocomplete="off" enterkeyhint="search"></label>
    <button type="button" class="sift" aria-expanded="false" aria-controls="sifting"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7c4-.4 6 .3 9 0M17.500 7H20M4 16.500h3.500M12 16.500c3 .3 5-.2 8 0"/><circle cx="15.200" cy="7" r="2.200"/><circle cx="9.700" cy="16.500" r="2.200"/></svg><span>Filters</span><b hidden></b></button>
    <div class="sifting" id="sifting" hidden>
      <fieldset class="where"><legend>Location</legend>
        <label><span>Continent</span><select name="continent"><option value="">Anywhere</option>${CONTINENTS.map((c) => `<option>${c}</option>`).join('')}</select></label>
        <label><span>Country</span><select name="country"></select></label>
        <label><span>City</span><select name="city"></select></label>
      </fieldset>
      ${chips('atmosphere', ATMOSPHERES)}
      ${chips('environment', ENVIRONMENTS)}
      <label class="only"><input type="checkbox" name="saved"><span>Only cafés I’ve saved</span></label>
      <div class="end"><button type="button" class="text" data-reset>Clear everything</button><button type="button" class="button" data-done></button></div>
    </div>
  </form>
  <p class="sr" role="status" id="found"></p>
</div>`;

export function wireToolbar(root) {
  const bar = root.querySelector('.explore-bar'), form = bar.querySelector('form'), panel = bar.querySelector('.sifting'), button = bar.querySelector('.sift'), q = form.elements.q;
  const open = (on) => { panel.hidden = !on; button.setAttribute('aria-expanded', String(on)); };
  function sync(f = filters()) {
    const { countries, cities } = places(f), n = activeCount(f), found = findCafes(f).length;
    if (q.value.trim() !== f.q.trim()) q.value = f.q;
    const fill = (name, any, list) => { form.elements[name].innerHTML = `<option value="">${any}</option>${list.map((v) => `<option>${esc(v)}</option>`).join('')}`; };
    fill('country', 'Any country', countries); fill('city', 'Any city', cities);
    for (const name of ['continent', 'country', 'city']) form.elements[name].value = f[name];
    for (const name of ['atmosphere', 'environment']) for (const box of form.querySelectorAll(`[name=${name}]`)) box.checked = f[name].includes(box.value);
    form.elements.saved.checked = f.saved;
    button.querySelector('b').hidden = !n; button.querySelector('b').textContent = n; button.setAttribute('aria-label', n ? `Filters, ${n} on` : 'Filters');
    const say = found === 1 ? '1 café' : `${found} cafés`;
    bar.querySelector('[data-done]').textContent = found ? `Show ${say}` : 'No cafés fit'; bar.querySelector('[data-reset]').hidden = !isFiltering(f);
    bar.querySelector('#found').textContent = isFiltering(f) ? `${say} found` : '';
  }
  form.addEventListener('submit', (e) => { e.preventDefault(); q.blur(); });
  form.addEventListener('input', (e) => { if (e.target === q) setFilters({ q: q.value }); });
  form.addEventListener('change', (e) => {
    const { name, value } = e.target;
    if (name === 'continent') setFilters({ continent: value, country: '', city: '' });
    else if (name === 'country') setFilters({ country: value, city: '' });
    else if (name === 'city') setFilters({ city: value });
    else if (name === 'saved') setFilters({ saved: e.target.checked });
    else if (name === 'atmosphere' || name === 'environment') setFilters({ [name]: [...form.querySelectorAll(`[name=${name}]:checked`)].map((b) => b.value) });
  });
  button.addEventListener('click', () => open(panel.hidden));
  bar.querySelector('[data-done]').addEventListener('click', () => { open(false); button.focus(); });
  bar.querySelector('[data-reset]').addEventListener('click', () => { resetFilters(); button.focus(); });
  const away = (e) => { if (!panel.hidden && !panel.contains(e.target) && !button.contains(e.target)) open(false); };
  const esc_ = (e) => { if (e.key === 'Escape' && !panel.hidden) { open(false); button.focus(); e.stopPropagation(); } };
  document.addEventListener('pointerdown', away); bar.addEventListener('keydown', esc_);
  const stop = onFilters(sync), hearts = () => sync(); document.addEventListener('nook:favourites', hearts); sync();
  return {
    view(name) { for (const a of bar.querySelectorAll('[data-view]')) { if (a.dataset.view === name) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); } open(false); },
    stop() { stop(); document.removeEventListener('pointerdown', away); document.removeEventListener('nook:favourites', hearts); },
  };
}
