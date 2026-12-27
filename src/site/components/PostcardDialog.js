import { art, esc } from '../lib.js';
import { cafeBySlug } from '../data/cafes.js';
import { Stamp } from './Stamp.js';

const back = (cafe, route) => `<button type="button" class="shut" aria-label="Put the postcard back"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5.500c5 4 9 8 14 13M19 5c-5 5-9 9-14 14"/></svg></button>
  <div class="picture">${art(cafe.art.name, { alt: cafe.art.alt, ratio: cafe.art.ratio, sizes: '(max-width: 760px) 92vw, 480px' })}</div>
  <div class="message">
    <div class="top"><div><h2 id="postcardTitle">${esc(cafe.name)}</h2><p class="place">${esc(cafe.city)}, ${esc(cafe.country)}</p></div>${Stamp(cafe)}</div>
    <p class="note">${esc(cafe.note)}</p>
    <dl><div><dt>Come for</dt><dd>${esc(cafe.hours)}</dd></div><div><dt>Listen for</dt><dd>${esc(cafe.listen)}</dd></div><div><dt>Order</dt><dd>${esc(cafe.order)}</dd></div><div><dt>Mood</dt><dd>${esc(cafe.moods.join(', '))}</dd></div></dl>
    <p class="soon">You can’t step inside this café yet. Its interior is still being painted.</p>
    ${route === 'explore' ? '<a class="button quiet" href="study.html">Open the Study Space</a>' : '<a class="button quiet" href="#/explore">See all the cafés</a>'}
  </div>`;

/** One dialog for every postcard. Anything with data-postcard="slug" opens it. */
export function wirePostcards(currentRoute) {
  const box = document.createElement('dialog');
  box.className = 'postcard-back';
  box.setAttribute('aria-labelledby', 'postcardTitle');
  document.body.append(box);
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-postcard]'), cafe = b && cafeBySlug(b.dataset.postcard);
    if (cafe) { box.innerHTML = back(cafe, currentRoute()); box.showModal(); box.scrollTop = 0; }
  });
  box.addEventListener('click', (e) => { if (e.target === box || e.target.closest('.shut, a')) box.close(); });
  addEventListener('hashchange', () => box.close());
}
