import { FeaturedCafesSection } from '../components/FeaturedCafesSection.js';
import { allCafes } from '../data/cafes.js';

/* A plain first stop. The world map and the full gallery belong to the next part and will replace this page's body. */
export const explore = {
  title: 'Explore · Nook',
  render: () => `<header class="page-head wrap"><h1>Explore</h1><p>The world map is still being drawn. Until it’s ready, these are the first cafés on the route.</p></header>
    ${FeaturedCafesSection({ cafes: allCafes(), title: 'The first five', intro: 'Pick up a postcard and turn it over.' })}`,
};
