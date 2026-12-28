import { art, esc } from '../lib.js';
import { allCafes, cafeBySlug, nationOf, CONTINENTS } from '../data/cafes.js';
import { filters, setFilters, resetFilters, onFilters, findCafes, isFiltering, plain } from '../data/search.js';
import world from '../data/world.json';
import compassUrl from '../../art/world/compass.webp';

const ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12.300c-5-.6-10 .2-15.500-.1M10.500 5.500C8.500 8 6.700 10 4.300 12.200c2.400 1.900 4.500 4 6.300 6.500"/></svg>';
export const MapView = () => `<section class="map-view" aria-label="World map" hidden>
  <div class="stage">
    <div class="unfolding" role="status"><img src="${compassUrl}" alt="" width="240" height="201"><p>Unfolding the map…</p></div>
    <p class="nation-tag" hidden></p>
    <div class="map-preview" hidden></div>
    <div class="map-tools"><button type="button" data-zoom="in" aria-label="Move closer" title="Move closer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5c.3 5-.2 9 0 14M5 12c5-.3 9 .2 14 0"/></svg></button><button type="button" data-zoom="out" aria-label="Move further away" title="Move further away"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12c5-.3 9 .2 14 0"/></svg></button></div>
    <button type="button" class="compass" aria-label="Straighten the map and see the whole world" title="See the whole world"><img src="${compassUrl}" alt="" width="240" height="201" draggable="false"></button>
    <aside class="map-panel" aria-label="Places" hidden tabindex="-1"></aside>
  </div>
  <div class="continents" role="group" aria-label="Fly to a continent">${CONTINENTS.map((c) => `<button type="button" data-continent="${c}">${c}</button>`).join('')}</div>
  <p class="map-hint"></p>
</section>`;

const row = (c) => `<li><button type="button" class="cafe-row" data-postcard="${c.slug}" aria-haspopup="dialog">${art(c.art.name, { ratio: c.art.ratio, sizes: '92px' })}<span><b>${esc(c.name)}</b><small>${esc(c.city)}, ${esc(c.country)}</small><em style="--ink:${c.ink}">${esc(c.atmosphere.slice(0, 2).join(', ').toLowerCase())}</em></span></button></li>`;
const many = (n) => (n === 1 ? 'One café' : `${n} cafés`);
const heading = (small, big) => `<p class="over">${small}</p><h2>${esc(big)}</h2>`;
const NAMES = new Map(world.countries.map((c) => [c.name, c]));

export function wireMap(root) {
  const view = root.querySelector('.map-view'), stage = view.querySelector('.stage'), panel = view.querySelector('.map-panel'), preview = view.querySelector('.map-preview'), tag = view.querySelector('.nation-tag'), unfolding = view.querySelector('.unfolding'), hint = view.querySelector('.map-hint');
  const still = matchMedia('(prefers-reduced-motion: reduce)'), touch = matchMedia('(pointer: coarse)').matches, narrow = matchMedia('(max-width: 760px)'), leaving = new AbortController();
  let world3d = null, starting = false, on = false, place = { country: '', city: '' }, waiting = null;

  /* ---------- the panel ---------- */
  const near = (country) => { // the closest café to a country that has none
    const c = NAMES.get(country); if (!c || !world3d) return null;
    return allCafes().map((k) => ({ k, p: world3d.locate(...k.coords) })).sort((a, b) => Math.hypot(a.p.x - c.x, a.p.z - c.z) - Math.hypot(b.p.x - c.x, b.p.z - c.z))[0]?.k;
  };
  function countriesLike(q) { const w = plain(q); return w.length < 2 ? [] : world.countries.filter((c) => plain(c.name).includes(w)).sort((a, b) => plain(a.name).indexOf(w) - plain(b.name).indexOf(w)).slice(0, 4); }
  function fill() {
    const f = filters(), all = allCafes(), fits = findCafes(f), { country, city } = place;
    let html = '';
    if (country) {
      const here = all.filter((c) => nationOf(c) === country), fit = fits.filter((c) => nationOf(c) === country), cities = [...new Set(here.map((c) => c.city))], list = (city ? here.filter((c) => c.city === city) : here).filter((c) => fit.includes(c)), hidden = (city ? here.filter((c) => c.city === city) : here).length - list.length;
      html = city ? `<button type="button" class="back" data-to="country">${ARROW}All of ${esc(country)}</button>${heading(esc(country), city)}` : `<button type="button" class="back" data-to="world">${ARROW}Back to the whole world</button>${heading(NAMES.get(country)?.continent || '', country)}`;
      if (!here.length) { const n = near(country); html += `<p class="none">There’s no café here yet.${n ? ` The nearest one is in ${esc(n.city)}, ${esc(n.country)}.` : ''}</p>${n ? `<ul class="rows">${row(n)}</ul>` : ''}`; }
      else {
        if (!city) html += `<h3>Cities</h3><div class="cities">${cities.map((c) => `<button type="button" data-city="${esc(c)}">${esc(c)} <small>${here.filter((k) => k.city === c).length}</small></button>`).join('')}</div>`;
        html += `<h3>${city ? many(list.length) : 'Cafés'}</h3>${list.length ? `<ul class="rows">${list.map(row).join('')}</ul>` : ''}`;
        if (hidden) html += `<p class="none">${list.length ? `${many(hidden)} here ${hidden === 1 ? 'doesn’t' : 'don’t'} fit your filters.` : 'Nothing here fits your filters.'} <button type="button" class="text" data-to="clear">Clear them</button></p>`;
        html += `<button type="button" class="text" data-to="gallery">See ${city ? esc(city) : 'these'} in the gallery</button>`;
      }
    } else if (isFiltering(f)) {
      const lands = f.q ? countriesLike(f.q) : [];
      html = `${heading(f.q.trim() ? `Looking for “${esc(f.q.trim())}”` : 'With your filters', fits.length ? many(fits.length) : 'Nothing found')}`;
      if (lands.length) html += `<h3>Countries</h3><div class="cities">${lands.map((c) => `<button type="button" data-country="${esc(c.name)}">${esc(c.name)}</button>`).join('')}</div>`;
      html += fits.length ? `<ul class="rows">${fits.map(row).join('')}</ul>` : `<p class="none">${lands.length ? 'No café matches, but you can still visit the country.' : 'Try another spelling, or fewer filters.'}</p>`;
      html += '<button type="button" class="text" data-to="clear">Clear the search</button>';
    }
    const was = panel.hidden, focused = panel.contains(document.activeElement);
    panel.innerHTML = html; panel.hidden = !html; panel.scrollTop = 0; stage.classList.toggle('with-panel', Boolean(html));
    if (focused) (html ? panel : stage.querySelector('canvas'))?.focus({ preventScroll: true });
    if (was !== panel.hidden || world3d) roomFor();
  }
  function roomFor() { const open = !panel.hidden; world3d?.inset(narrow.matches ? { right: 0, bottom: open ? panel.offsetHeight * .8 : 0 } : { right: open ? panel.offsetWidth + 20 : 0, bottom: 0 }); }

  function go(next, { fly = true } = {}) {
    const from = place; place = { country: '', city: '', ...next }; showPreview(null);
    fill(); if (!world3d) return;
    world3d.choose(place.country);
    if (!fly) return;
    const here = allCafes().filter((c) => nationOf(c) === place.country);
    if (place.city) world3d.toCafes(here.filter((c) => c.city === place.city)); else if (place.country) world3d.toCountry(place.country, here); else if (from.country) world3d.toWorld();
  }

  /* ---------- hovering ---------- */
  let shownFor = null;
  function showPreview(cafes, el) {
    if (!cafes) { if (!el || el === shownFor) { preview.hidden = true; shownFor = null; } return; }
    const c = cafes[0], more = cafes.length > 1; shownFor = el; tag.hidden = true;
    preview.innerHTML = more ? `<div class="trio">${cafes.slice(0, 3).map((k) => art(k.art.name, { ratio: k.art.ratio, sizes: '100px' })).join('')}</div><h3>${cafes.length} cafés</h3><p class="place">${esc([...new Set(cafes.map((k) => k.city))].slice(0, 4).join(', '))}</p>` : `${art(c.art.name, { ratio: c.art.ratio, sizes: '230px', alt: '' })}<h3>${esc(c.name)}</h3><p class="place">${esc(c.city)}, ${esc(c.country)}</p>`;
    preview.hidden = false;
    const s = stage.getBoundingClientRect(), b = el.getBoundingClientRect(), w = preview.offsetWidth, h = preview.offsetHeight, x = b.left + b.width / 2 - s.left, y = b.top - s.top, right = x + 30 + w < s.width - (panel.hidden || narrow.matches ? 10 : panel.offsetWidth + 24);
    preview.style.transform = `translate(${Math.max(8, right ? x + 30 : x - 30 - w)}px, ${Math.max(8, Math.min(s.height - h - 8, y - h * .4))}px)`;
  }

  /* ---------- waking the 3D world, once, when the map is first looked at ---------- */
  async function start() {
    if (starting) return; starting = true;
    try {
      const { createWorld, locate } = await import('./world3d.js');
      world3d = await createWorld(stage, { still: still.matches, signal: leaving.signal, on: {
        country: (name) => { if (name && name === place.country && !place.city) return; if (!name && !place.country) return; go({ country: name || '' }); },
        hover: (name, x, y) => { tag.hidden = !name || !preview.hidden; if (name) { tag.textContent = name; tag.style.transform = `translate(${x + 14}px, ${y + 18}px)`; } },
        preview: showPreview, lost: failed,
      } });
      world3d.locate = locate;
    } catch (e) { if (e.name !== 'AbortError') failed(e); return; }
    unfolding.hidden = true; stage.classList.add('ready');
    const needle = view.querySelector('.compass img'); world3d.compass((az) => { needle.style.rotate = `${(az * 180 / Math.PI).toFixed(1)}deg`; });
    world3d.show(findCafes()); fill(); if (!on) world3d.pause();
    if (waiting) { const w = waiting; waiting = null; w(); }
    view.dispatchEvent(new CustomEvent('nook:map', { bubbles: true, detail: world3d }));
  }
  function failed() {
    if (leaving.signal.aborted) return;
    world3d?.dispose(); world3d = null; stage.classList.remove('ready'); stage.classList.add('flat'); unfolding.hidden = false;
    unfolding.innerHTML = '<h2>The map won’t unfold here</h2><p>This browser can’t draw it in 3D. Every café is in the gallery too.</p><a class="button" href="#/explore/gallery">Open the Café Gallery</a>';
  }

  /* ---------- hands ---------- */
  view.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.zoom) world3d?.zoom(b.dataset.zoom === 'in' ? .72 : 1.39);
    else if (b.classList.contains('compass')) { place = { country: '', city: '' }; fill(); world3d?.choose(''); world3d?.toWorld(); }
    else if (b.dataset.continent) { place = { country: '', city: '' }; fill(); world3d?.choose(''); world3d?.toContinent(b.dataset.continent); }
    else if (b.dataset.country) go({ country: b.dataset.country });
    else if (b.dataset.city) go({ country: place.country, city: b.dataset.city });
    else if (b.dataset.to === 'world') go({});
    else if (b.dataset.to === 'country') go({ country: place.country });
    else if (b.dataset.to === 'clear') resetFilters();
    else if (b.dataset.to === 'gallery') { setFilters({ q: '', continent: '', country: place.country, city: place.city }); location.hash = '#/explore/gallery'; }
  });
  view.addEventListener('keydown', (e) => { if (e.key !== 'Escape' || !place.country) return; go(place.city ? { country: place.country } : {}); });
  hint.textContent = touch ? 'Drag to turn the world, pinch to come closer, or tap a country.' : 'Drag to turn the world, scroll to come closer, or choose a country.';

  let flying = 0;
  const changed = () => {
    const f = filters(), fits = findCafes(f); world3d?.show(fits);
    if (place.country && (f.q || (f.country && f.country !== place.country) || (isFiltering(f) && !fits.some((c) => nationOf(c) === place.country)))) { place = { country: '', city: '' }; world3d?.choose(''); }
    fill();
    clearTimeout(flying); flying = setTimeout(() => { if (!world3d || !on || place.country) return; if (isFiltering(f) && fits.length) world3d.toCafes(fits, 6); else if (!isFiltering(f)) world3d.toWorld(); }, 450);
  };
  const stop = onFilters(changed), hearts = () => { if (filters().saved) changed(); };
  document.addEventListener('nook:favourites', hearts); narrow.addEventListener('change', roomFor);

  return {
    /** Show or hide the map; `slug` flies to one café. */
    show(yes, slug) {
      on = yes; view.hidden = !yes; preview.hidden = true;
      if (!yes) { world3d?.pause(); return; }
      start(); world3d?.resume();
      const cafe = slug && cafeBySlug(slug);
      if (cafe) { const visit = () => { if (!findCafes().includes(cafe)) resetFilters(); clearTimeout(flying); go({ country: nationOf(cafe), city: cafe.city }); }; if (world3d) visit(); else waiting = visit; }
    },
    stop() { leaving.abort(); stop(); clearTimeout(flying); document.removeEventListener('nook:favourites', hearts); narrow.removeEventListener('change', roomFor); world3d?.dispose(); },
  };
}
