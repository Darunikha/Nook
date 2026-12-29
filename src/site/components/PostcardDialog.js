import { art, esc } from '../lib.js';
import { cafeBySlug } from '../data/cafes.js';
import { isFavourite, toggleFavourite } from '../data/favourites.js';
import { enterHref } from '../data/interiors.js';
import { Stamp } from './Stamp.js';

export const HeartButton = (cafe, className = '') => `<button type="button" class="heart ${className}" data-favourite="${cafe.slug}" aria-pressed="${isFavourite(cafe.slug)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.300C6 16.200 3.300 12.800 3.400 9c.1-5 6.600-6.400 8.600-1.700C14 2.600 20.500 4 20.600 9c.1 3.800-2.600 7.200-8.600 11.300z"/></svg><span>${isFavourite(cafe.slug) ? 'Saved' : 'Save café'}</span></button>`;

/** The facts on the back of a postcard; the café's own page uses them too. */
export const Facts = (cafe) => `<dl><div><dt>Atmosphere</dt><dd>${esc(cafe.atmosphere.join(', '))}</dd></div><div><dt>Seating</dt><dd>${esc(cafe.environment.join(', '))}</dd></div><div><dt>Come for</dt><dd>${esc(cafe.hours)}</dd></div><div><dt>Listen for</dt><dd>${esc(cafe.listen)}</dd></div><div><dt>Order</dt><dd>${esc(cafe.order)}</dd></div>${cafe.verified && cafe.address ? `<div><dt>Address</dt><dd>${esc(cafe.address)}</dd></div>` : ''}</dl>`;
export const Imagined = (cafe) => (cafe.verified ? '' : `<p class="soon">An imagined café. You won’t find it in the real ${esc(cafe.city)}.</p>`);

const back = (cafe) => `<button type="button" class="shut" aria-label="Put the postcard back"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5.500c5 4 9 8 14 13M19 5c-5 5-9 9-14 14"/></svg></button>
  <div class="picture">${art(cafe.art.name, { alt: cafe.art.alt, ratio: cafe.art.ratio, sizes: '(max-width: 760px) 92vw, 480px' })}</div>
  <div class="message">
    <div class="top"><div><h2 id="postcardTitle">${esc(cafe.name)}</h2><p class="place">${esc(cafe.city)}, ${esc(cafe.country)}</p></div>${Stamp(cafe)}</div>
    <p class="note">${esc(cafe.note)}</p>
    ${Facts(cafe)}
    <div class="doors"><a class="button" href="${enterHref(cafe.slug)}">Enter Café</a>${HeartButton(cafe)}</div>
    <p class="elsewhere"><a href="#/explore/on-the-map/${cafe.slug}">Show it on the map</a></p>
    ${Imagined(cafe)}
  </div>`;

/** One dialog for every postcard. Anything with data-postcard="slug" opens it; data-favourite="slug" saves a café. */
export function wirePostcards() {
  const box = document.createElement('dialog');
  box.className = 'postcard-back';
  box.setAttribute('aria-labelledby', 'postcardTitle');
  document.body.append(box);
  document.addEventListener('click', (e) => {
    const heart = e.target.closest('[data-favourite]');
    if (heart) { toggleFavourite(heart.dataset.favourite); return; }
    const b = e.target.closest('[data-postcard]'), cafe = b && cafeBySlug(b.dataset.postcard);
    if (cafe) { box.innerHTML = back(cafe); box.showModal(); box.scrollTop = 0; }
  });
  // every heart on the page agrees
  document.addEventListener('nook:favourites', () => {
    for (const h of document.querySelectorAll('[data-favourite]')) { const on = isFavourite(h.dataset.favourite); h.setAttribute('aria-pressed', String(on)); h.querySelector('span').textContent = on ? 'Saved' : 'Save café'; }
  });
  box.addEventListener('click', (e) => { if (e.target === box || e.target.closest('.shut, a')) box.close(); });
  addEventListener('hashchange', () => box.close());
}
