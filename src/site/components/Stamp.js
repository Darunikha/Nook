import { esc } from '../lib.js';

/* one small engraving for each café */
const MOTIF = {
  'cafe-lilas': '<path d="M30 62c0-16 1-24 4-36M31 48c-7-2-11-7-12-13M32 42c6-2 9-6 11-11"/><g class="f"><circle cx="34" cy="17" r="4"/><circle cx="29" cy="22" r="4"/><circle cx="39" cy="22" r="4"/><circle cx="34" cy="27" r="4"/><circle cx="18" cy="32" r="3.500"/><circle cx="23" cy="35" r="3.500"/><circle cx="44" cy="29" r="3.500"/><circle cx="40" cy="33" r="3.500"/></g>',
  komorebi: '<path class="f" d="M30 14l5 11 8-5-2 10 11 0-8 8 4 6-12 0-6 7-6-7-12 0 4-6-8-8 11 0-2-10 8 5z"/><path d="M30 26v37"/>',
  'rain-and-pages': '<path class="f" d="M11 38a19 17 0 0138 0q-5-4-9.500 0-4.500-4-9.500 0-5-4-9.500 0-4.500-4-9.500 0z"/><path d="M30 17v37c0 7 9 7 9 0M14 12l-2 6M46 10l-2 6M52 22l-2 6"/>',
  'casa-del-limone': '<path class="f" d="M22 52c-6-14-3-29 0-38 4 9 7 24 0 38zM39 52c-4-9-2-19 0-25 3 6 5 16 0 25z"/><path d="M22 60V34M39 60V42M8 58c14-6 30-6 44 0"/>',
  thalassa: '<path class="f" d="M29 14v31H13zM33 21l14 24H33z"/><path d="M12 50h37l-6 8H18zM7 64c5-4 8 0 12 0s7-4 12 0 8 0 12 0 6-3 10 0"/>',
};

export const Stamp = (cafe, { postmark = true } = {}) => `<div class="stamp-wrap" style="--ink:${cafe.ink}" aria-hidden="true">
  <div class="stamp"><svg viewBox="0 0 60 72">${MOTIF[cafe.slug] || '<circle class="f" cx="30" cy="36" r="14"/>'}</svg><span>${esc(cafe.country)}</span></div>
  ${postmark ? `<svg class="postmark" viewBox="0 0 120 80"><defs><path id="pm-${cafe.slug}" d="M14 40a26 26 0 0152 0"/></defs><circle cx="40" cy="40" r="35"/><circle cx="40" cy="40" r="20"/><text><textPath href="#pm-${cafe.slug}" startOffset="50%">${esc(cafe.city.toUpperCase())}</textPath></text><path d="M31 40h18M35 34h10M35 46h10M78 24c7-5 12 5 20 0s12 4 20 0M80 35c7-5 12 5 20 0s12 4 18 0M80 46c7-5 12 5 20 0s12 4 18 0M78 57c7-5 12 5 20 0s12 4 20 0"/></svg>` : ''}
</div>`;
