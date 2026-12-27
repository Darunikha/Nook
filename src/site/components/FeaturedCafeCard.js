import { art, esc } from '../lib.js';
import { Stamp } from './Stamp.js';

/** The front of a postcard. The café's name is a button that covers the card and turns it over. */
export function FeaturedCafeCard(cafe) {
  const wide = cafe.art.ratio[0] > cafe.art.ratio[1];
  return `<li class="postcard ${wide ? 'wide' : 'tall'}">
    <div class="picture">${art(cafe.art.name, { alt: cafe.art.alt, ratio: cafe.art.ratio, sizes: wide ? '(max-width: 760px) 92vw, 600px' : '(max-width: 760px) 92vw, (max-width: 1040px) 46vw, 390px' })}</div>
    <div class="caption">
      <div>
        <h3><button type="button" data-postcard="${cafe.slug}" aria-haspopup="dialog">${esc(cafe.name)}</button></h3>
        <p class="place">${esc(cafe.city)}, ${esc(cafe.country)}</p>
      </div>
      ${Stamp(cafe)}
      <p class="blurb">${esc(cafe.blurb)}</p>
      <p class="mood" style="--ink:${cafe.ink}"><span class="sr">Mood: </span>${esc(cafe.moods[0].toLowerCase())}</p>
    </div>
  </li>`;
}
