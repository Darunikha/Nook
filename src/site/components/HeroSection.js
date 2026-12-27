import { IllustratedCafeStreet } from './IllustratedCafeStreet.js';

export const HeroSection = () => `<section class="hero" aria-labelledby="heroTitle">
  ${IllustratedCafeStreet()}
  <div class="hero-note">
    <h1 id="heroTitle">Find your little corner of the world.</h1>
    <p>Explore charming cafés across the world, discover new atmospheres and find a place where you can focus, create and unwind.</p>
    <a class="button" href="#/explore">Explore Cafés</a>
  </div>
</section>`;
