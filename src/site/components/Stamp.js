import { esc } from '../lib.js';

/* one small engraving for each café */
const MOTIF = {
  'cafe-lilas': '<path d="M30 62c0-16 1-24 4-36M31 48c-7-2-11-7-12-13M32 42c6-2 9-6 11-11"/><g class="f"><circle cx="34" cy="17" r="4"/><circle cx="29" cy="22" r="4"/><circle cx="39" cy="22" r="4"/><circle cx="34" cy="27" r="4"/><circle cx="18" cy="32" r="3.500"/><circle cx="23" cy="35" r="3.500"/><circle cx="44" cy="29" r="3.500"/><circle cx="40" cy="33" r="3.500"/></g>',
  komorebi: '<path class="f" d="M30 14l5 11 8-5-2 10 11 0-8 8 4 6-12 0-6 7-6-7-12 0 4-6-8-8 11 0-2-10 8 5z"/><path d="M30 26v37"/>',
  'rain-and-pages': '<path class="f" d="M11 38a19 17 0 0138 0q-5-4-9.500 0-4.500-4-9.500 0-5-4-9.500 0-4.500-4-9.500 0z"/><path d="M30 17v37c0 7 9 7 9 0M14 12l-2 6M46 10l-2 6M52 22l-2 6"/>',
  'casa-del-limone': '<path class="f" d="M22 52c-6-14-3-29 0-38 4 9 7 24 0 38zM39 52c-4-9-2-19 0-25 3 6 5 16 0 25z"/><path d="M22 60V34M39 60V42M8 58c14-6 30-6 44 0"/>',
  thalassa: '<path class="f" d="M29 14v31H13zM33 21l14 24H33z"/><path d="M12 50h37l-6 8H18zM7 64c5-4 8 0 12 0s7-4 12 0 8 0 12 0 6-3 10 0"/>',
  hlyja: '<path class="f" d="M8 50l14-22 8 11 8-14 15 25z"/><path d="M10 18c8-6 12 6 20 0s12 5 20-1M14 26c7-5 10 4 16 0M8 60h45"/>',
  'mua-nho': '<path d="M30 8v9M30 50v14M25 64h10"/><path class="f" d="M30 17c16 0 18 33 0 33s-16-33 0-33z"/><path d="M30 17c6 8 6 25 0 33-6-8-6-25 0-33z"/>',
  gulab: '<path class="f" d="M14 58V34c0-7 6-7 7-13 5 0 6-5 9-9 3 4 4 9 9 9 1 6 7 6 7 13v24z"/><path d="M22 58V42c0-9 16-9 16 0v16"/>',
  hoshino: '<path class="f" d="M38 12a20 20 0 10 10 32A17 17 0 0138 12z"/><path d="M44 20l2 5 5 1-4 3 1 5-4-3-5 3 2-5-4-4h5zM16 60h30"/>',
  'the-last-page': '<path class="f" d="M30 24c-6-5-14-5-20-3v32c6-2 14-2 20 3 6-5 14-5 20-3V21c-6-2-14-2-20 3z"/><path d="M30 24v32M16 30l8 1M16 38l8 1M36 31l8-1M36 39l8-1"/>',
  'la-jacaranda': '<path d="M30 64c0-12-2-18 0-28M30 48c-5-2-8-6-9-10M31 44c5-2 8-5 9-9"/><g class="f"><circle cx="22" cy="28" r="9"/><circle cx="38" cy="27" r="9"/><circle cx="30" cy="18" r="9"/></g>',
  'cedar-and-salt': '<path class="f" d="M30 8l9 15h-5l8 13h-6l9 15H15l9-15h-6l8-13h-5z"/><path d="M30 51v13M12 64h36"/>',
  'el-ultimo-tango': '<path class="f" d="M30 34c-13-2-15-20-2-20 1-8 16-6 14 3 9 4 1 18-12 17z"/><path d="M30 34c2 12-2 20-2 31M29 48c-7-1-10-5-11-9 6 0 10 3 11 9M29 22c3-3 7-1 6 3"/>',
  'mar-de-flores': '<g class="f"><circle cx="30" cy="18" r="7"/><circle cx="20" cy="26" r="7"/><circle cx="40" cy="26" r="7"/><circle cx="24" cy="37" r="7"/><circle cx="36" cy="37" r="7"/></g><path d="M8 54c5-4 8 0 12 0s7-4 12 0 8 0 12 0 5-3 8-2M12 62c5-4 8 0 12 0s7-4 12 0 7 0 10-1"/>',
  'riad-nour': '<path class="f" d="M30 12l6 8 10-1-1 10 8 6-8 6 1 10-10-1-6 8-6-8-10 1 1-10-8-6 8-6-1-10 10 1z"/><circle cx="30" cy="35" r="7"/>',
  protea: '<path class="f" d="M30 60C14 50 12 34 14 24c5 2 7 5 8 9 0-8 3-15 8-20 5 5 8 12 8 20 1-4 3-7 8-9 2 10 0 26-16 36z"/><path d="M30 60v8M22 33c0 9 3 15 8 20M38 33c0 9-3 15-8 20"/>',
  'buna-bet': '<path class="f" d="M27 28h6c14 4 16 30-3 30s-17-26-3-30z"/><path d="M27 28l-1-12h8l-1 12M42 38c6-1 7-6 10-7M20 36c-8-2-6-14 6-15M20 64h20"/>',
  'little-lane': '<path d="M8 16c10 12 34 12 44 0"/><g class="f"><circle cx="16" cy="26" r="4"/><circle cx="30" cy="29" r="4"/><circle cx="44" cy="26" r="4"/><path d="M16 40h24c0 14-4 20-12 20s-12-6-12-20z"/></g><path d="M40 44c8-1 8 9-2 9"/>',
  'salt-light': '<path class="f" d="M10 48c1-16 9-26 21-30-4 10-5 20-1 30zM30 48c1-12 7-20 18-23-4 8-5 15-1 23z"/><path d="M8 50h44M8 60c5-4 8 0 12 0s7-4 12 0 8 0 12 0 5-2 8-2"/>',
  alpenglow: '<path class="f" d="M6 50l16-30 9 16 6-9 17 23z"/><path d="M17 30l5 4 5-4M10 58h38M18 65h24"/><circle cx="43" cy="17" r="5"/>',
};

export const Stamp = (cafe, { postmark = true } = {}) => `<div class="stamp-wrap" style="--ink:${cafe.ink}" aria-hidden="true">
  <div class="stamp"><svg viewBox="0 0 60 72">${MOTIF[cafe.slug] || '<circle class="f" cx="30" cy="36" r="14"/>'}</svg><span>${esc(cafe.country)}</span></div>
  ${postmark ? `<svg class="postmark" viewBox="0 0 120 80"><defs><path id="pm-${cafe.slug}" d="M14 40a26 26 0 0152 0"/></defs><circle cx="40" cy="40" r="35"/><circle cx="40" cy="40" r="20"/><text><textPath href="#pm-${cafe.slug}" startOffset="50%">${esc(cafe.city.toUpperCase())}</textPath></text><path d="M31 40h18M35 34h10M35 46h10M78 24c7-5 12 5 20 0s12 4 20 0M80 35c7-5 12 5 20 0s12 4 18 0M80 46c7-5 12 5 20 0s12 4 18 0M78 57c7-5 12 5 20 0s12 4 20 0"/></svg>` : ''}
</div>`;
