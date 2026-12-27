import { art } from '../lib.js';

/** The painted street. This is the flat picture, shown at once and kept wherever 3D isn't available;
    wireStreet lays the 3D version exactly over it. The steam is drawn in the picture's own coordinates, so it stays on the cup at any size. */
export const IllustratedCafeStreet = () => `<div class="street">
  ${art('street', { ratio: [1376, 768], eager: true, sizes: '(max-width: 640px) 230vw, (max-width: 1500px) 100vw, 1500px', alt: 'A watercolour café street: a coral café with hanging flowers and a table outside, and tall painted houses along a winding cobbled lane' })}
  <svg class="steam" viewBox="0 0 1376 768" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M402 540c-7-9 7-14 0-25s5-13 1-22"/><path d="M413 540c-6-8 7-15 1-24s6-14 2-20"/></svg>
</div>`;

/** Turn the street 3D once the page is up. Returns a function that takes it down again. */
export function wireStreet(root) {
  const box = root.querySelector('.street');
  let gone = false, stage = null;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // three.js is only fetched here, so no other page pays for it
  import('../street3d.js').then((m) => (gone ? null : m.mountStreet3D(box, { still }))).then((s) => { stage = s; if (gone) s?.dispose(); else if (s) box.dispatchEvent(new CustomEvent('street-ready', { detail: s, bubbles: true })); })
    .catch(() => { /* no WebGL here: the flat painting stays */ });
  return () => { gone = true; stage?.dispose(); };
}
