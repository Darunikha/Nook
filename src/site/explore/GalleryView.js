import { FeaturedCafeCard } from '../components/FeaturedCafeCard.js';
import { filters, isFiltering, resetFilters, onFilters, findCafes } from '../data/search.js';
import { allCafes } from '../data/cafes.js';

export const GalleryView = () => `<section class="gallery-view wrap" aria-label="Café gallery" hidden><div class="gallery-head"><p class="tally"></p><button type="button" class="text" data-clear>Clear the search</button></div><ul class="gallery"></ul><div class="nothing" hidden><h2>No café like that yet</h2><p>Nobody has painted one that fits everything you asked for. Try fewer filters, or a different town.</p><button type="button" class="button" data-clear>See all the cafés</button></div></section>`;

export function wireGallery(root) {
  const box = root.querySelector('.gallery-view'), list = box.querySelector('.gallery');
  let drawn = '';
  function draw() {
    const cafes = findCafes(), key = cafes.map((c) => c.slug).join();
    box.querySelector('.tally').textContent = isFiltering() ? `${cafes.length} of ${allCafes().length} postcards` : 'Pick up a postcard and turn it over.';
    box.querySelector('.gallery-head [data-clear]').hidden = !isFiltering() || !cafes.length;
    box.querySelector('.nothing').hidden = cafes.length > 0;
    if (key === drawn) return;
    drawn = key; list.innerHTML = cafes.map(FeaturedCafeCard).join('');
  }
  box.addEventListener('click', (e) => { if (e.target.closest('[data-clear]')) resetFilters(); });
  const stop = onFilters(draw), hearts = () => { if (filters().saved) draw(); };
  document.addEventListener('nook:favourites', hearts); draw();
  return { show(on) { box.hidden = !on; }, stop() { stop(); document.removeEventListener('nook:favourites', hearts); } };
}
