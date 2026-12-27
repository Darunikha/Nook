import { art } from '../lib.js';
import { Logo } from './Logo.js';
import { links } from './Navbar.js';

export const Footer = () => `<footer class="site-footer">
  <div class="wrap">
    <div>${Logo('#/')}<p>A little corner of the world where you can find your perfect place to study.</p></div>
    <nav aria-label="Footer"><ul>${links().map((l) => `<li><a href="${l.href}">${l.label}</a></li>`).join('')}</ul></nav>
    <p class="bye">See you at the corner table.</p>
  </div>
  <div class="rooftops">${art('rooftops', { ratio: [2400, 400], sizes: '(max-width: 1200px) 1200px, 100vw' })}</div>
</footer>`;
