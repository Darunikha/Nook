import { art, esc } from '../lib.js';
import { cafeBySlug } from '../data/cafes.js';
import { Stamp } from '../components/Stamp.js';
import { HeartButton, Facts, Imagined } from '../components/PostcardDialog.js';

/* A café's front door: #/cafe/<slug>. The interior belongs to the next part of Nook and will open from here. */
export const cafe = {
  title: ([slug]) => `${cafeBySlug(slug)?.name || 'Café'} · Nook`,
  known: ([slug]) => Boolean(cafeBySlug(slug)),
  render([slug]) {
    const c = cafeBySlug(slug), wide = c.art.ratio[0] > c.art.ratio[1];
    return `<article class="doorstep wrap ${wide ? 'wide-art' : ''}">
      <div class="picture">${art(c.art.name, { alt: c.art.alt, ratio: c.art.ratio, eager: true, sizes: wide ? '(max-width: 900px) 92vw, 720px' : '(max-width: 900px) 92vw, 520px' })}</div>
      <div class="inside">
        <div class="top"><div><h1>${esc(c.name)}</h1><p class="place">${esc(c.city)}, ${esc(c.country)}</p></div>${Stamp(c)}</div>
        <p class="lead">${esc(c.blurb)}</p>
        <div class="notice"><h2>The door isn’t open yet</h2><p>The inside of this café is still being painted. You can save it for later, or start working now in the Study Space.</p>
          <div class="doors"><a class="button" href="study.html">Open the Study Space</a>${HeartButton(c)}</div></div>
        ${Facts(c)}${Imagined(c)}
        <p class="elsewhere"><a href="#/explore/on-the-map/${c.slug}">Show it on the map</a><a href="#/explore/gallery">Back to the gallery</a></p>
      </div>
    </article>`;
  },
};
