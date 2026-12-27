/* Small helpers shared by the components. Components are functions that return HTML strings. */
const files = import.meta.glob('../art/*.webp', { eager: true, query: '?url', import: 'default' });

/** An illustration in every size it was painted at. `name` matches the files in src/art. */
export function art(name, { alt = '', sizes, ratio, eager = false, className = '' }) {
  const found = Object.entries(files)
    .map(([path, url]) => ({ url, m: path.match(/\/([a-z]+)-(\d+)\.webp$/) }))
    .filter(({ m }) => m?.[1] === name)
    .map(({ url, m }) => ({ url, w: +m[2] }))
    .sort((a, b) => a.w - b.w);
  const [w, h] = ratio;
  return `<img class="${className}" src="${found.at(-1).url}" srcset="${found.map((f) => `${f.url} ${f.w}w`).join(', ')}" sizes="${sizes}" width="${w}" height="${h}" alt="${esc(alt)}" ${eager ? 'fetchpriority="high"' : 'loading="lazy"'} decoding="async">`;
}

const ESC = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
export const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ESC[c]);
