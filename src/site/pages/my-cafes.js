import { FeaturedCafeCard } from '../components/FeaturedCafeCard.js';
import { favouriteCafes } from '../data/favourites.js';

const Saved = () => { const list = favouriteCafes(); return list.length ? `<div class="heading"><h2>Saved for later</h2><p>Cafés you’d like to come back to.</p></div><ul class="gallery">${list.map(FeaturedCafeCard).join('')}</ul>` : ''; };

/* The passport, still blank. Stamps arrive with the passport itself; saved cafés are kept underneath. */
export const myCafes = {
  title: 'My Cafés · Nook',
  render: () => `<section class="passport-page wrap">
    <div class="passport">
      <div class="leaf"><h1>My Cafés</h1><p>This is your café passport. Every café you visit will leave a stamp on these pages.</p><p>The stamps are still being carved, but the first three cafés are open: Café Lilas, Komorebi and Rain &amp; Pages. Go in and find your corner.</p><a class="button" href="#/explore">Look at the cafés</a></div>
      <div class="leaf blank" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
    </div>
  </section>
  <section class="saved-cafes wrap">${Saved()}</section>`,
  mount(root) {
    const draw = () => { root.querySelector('.saved-cafes').innerHTML = Saved(); };
    document.addEventListener('nook:favourites', draw);
    return () => document.removeEventListener('nook:favourites', draw);
  },
};
