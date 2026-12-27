import { Logo } from './Logo.js';

/** The one list of places in Nook. `root` is where the site lives when linking from another page. */
export const links = (root = '') => [
  { id: 'home', label: 'Home', href: `${root}#/` },
  { id: 'explore', label: 'Explore', href: `${root}#/explore` },
  { id: 'my-cafes', label: 'My Cafés', href: `${root}#/my-cafes` },
  { id: 'study', label: 'Study Space', href: 'study.html' },
];

export const Navbar = ({ active, root = '' }) => `<header class="site-nav">
  <nav class="bar" aria-label="Main">
    ${Logo(`${root}#/`)}
    <ul id="navLinks">${links(root).map((l) => `<li><a href="${l.href}" data-nav="${l.id}"${l.id === active ? ' aria-current="page"' : ''}>${l.label}</a></li>`).join('')}</ul>
    <a class="round" href="study.html#/settings" aria-label="Profile and settings" title="Profile and settings"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8.300" r="4"/><path d="M4.300 20.500c.6-4.400 3.700-6.700 7.700-6.700s7.100 2.300 7.700 6.700"/></svg></a>
    <button type="button" class="round menu" aria-label="Menu" aria-expanded="false" aria-controls="navLinks"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7.300c5-.6 11 .5 16 0M4 12.200c6 .5 10-.6 16 0M4 17c5-.5 10 .5 16 0"/></svg></button>
  </nav>
</header>`;

export function wireNavbar(mount) {
  const bar = mount.querySelector('.site-nav'), button = bar.querySelector('.menu');
  const set = (open) => { bar.classList.toggle('open', open); button.setAttribute('aria-expanded', String(open)); };
  button.addEventListener('click', () => set(!bar.classList.contains('open')));
  bar.querySelector('ul').addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  document.addEventListener('click', (e) => { if (!bar.contains(e.target)) set(false); });
  bar.addEventListener('keydown', (e) => { if (e.key === 'Escape' && bar.classList.contains('open')) { set(false); button.focus(); } });
}

export function setActive(mount, id) {
  for (const a of mount.querySelectorAll('[data-nav]')) { if (a.dataset.nav === id) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }
}
