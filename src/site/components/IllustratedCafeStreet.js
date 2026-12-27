import { art } from '../lib.js';

/** The painted street. The steam is drawn in the picture's own coordinates, so it stays on the cup at any size. */
export const IllustratedCafeStreet = () => `<div class="street">
  ${art('street', { ratio: [1376, 768], eager: true, sizes: '(max-width: 640px) 230vw, (max-width: 1500px) 100vw, 1500px', alt: 'A watercolour café street: a coral café with hanging flowers and a table outside, and tall painted houses along a winding cobbled lane' })}
  <svg class="steam" viewBox="0 0 1376 768" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M402 540c-7-9 7-14 0-25s5-13 1-22"/><path d="M413 540c-6-8 7-15 1-24s6-14 2-20"/></svg>
</div>`;
