import { FeaturedCafeCard } from './FeaturedCafeCard.js';

export const FeaturedCafesSection = ({ cafes, title = 'Around the World', intro = 'Five postcards to start with. Pick one up and turn it over.' }) => `<section class="around wrap" aria-labelledby="aroundTitle">
  <div class="heading"><h2 id="aroundTitle">${title}</h2><p>${intro}</p></div>
  <ul class="postcards">${cafes.map(FeaturedCafeCard).join('')}</ul>
</section>`;
