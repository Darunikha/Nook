import { HeroSection } from '../components/HeroSection.js';
import { FeaturedCafesSection } from '../components/FeaturedCafesSection.js';
import { ContinueJourneySection } from '../components/ContinueJourneySection.js';
import { featuredCafes } from '../data/cafes.js';
import { readJourney } from '../data/journey.js';

export const home = {
  title: 'Nook: find your little corner of the world',
  render: () => HeroSection() + FeaturedCafesSection({ cafes: featuredCafes() }) + ContinueJourneySection(readJourney()),
};
