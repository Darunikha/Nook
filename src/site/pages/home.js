import { HeroSection } from '../components/HeroSection.js';
import { wireStreet } from '../components/IllustratedCafeStreet.js';
import { FeaturedCafesSection } from '../components/FeaturedCafesSection.js';
import { ContinueJourneySection } from '../components/ContinueJourneySection.js';
import { featuredCafes } from '../data/cafes.js';
import { readJourney } from '../data/journey.js';

export const home = {
  title: 'Nook: find your little corner of the world',
  render: () => HeroSection() + FeaturedCafesSection({ cafes: featuredCafes() }) + ContinueJourneySection(readJourney()),
  // runs after render; what it returns runs when the page is left
  mount: (root) => wireStreet(root),
};
