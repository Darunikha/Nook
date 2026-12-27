/* The illustrated site: a small hash router over pages. To add a page, write it in pages/ and list it here. */
import { Navbar, wireNavbar, setActive } from './components/Navbar.js';
import { Footer } from './components/Footer.js';
import { wirePostcards } from './components/PostcardDialog.js';
import { home } from './pages/home.js';
import { explore } from './pages/explore.js';
import { myCafes } from './pages/my-cafes.js';

const ROUTES = { home, explore, 'my-cafes': myCafes };
// the journal used to live at this address, so its old bookmarks go on to the Study Space
const JOURNAL = ['room', 'notes', 'timer', 'goals', 'settings', 'sounds'];

const nav = document.getElementById('nav'), main = document.getElementById('main');
const path = () => location.hash.replace(/^#\/?/, '');
let current = null, leave = null;

function show() {
  const name = path();
  if (name === 'main') { main.focus(); return; } // the skip link
  if (JOURNAL.includes(name)) { location.replace(`study.html#/${name}`); return; }
  const first = current === null, next = Object.hasOwn(ROUTES, name) ? name : 'home';
  if (next === current) { scrollTo(0, 0); return; }
  current = next;
  document.title = ROUTES[current].title;
  leave?.();
  main.innerHTML = ROUTES[current].render();
  leave = ROUTES[current].mount?.(main);
  setActive(nav, current);
  if (first) return;
  scrollTo(0, 0);
  main.focus({ preventScroll: true });
}

nav.innerHTML = Navbar({ active: 'home' });
wireNavbar(nav);
document.getElementById('footer').innerHTML = Footer();
wirePostcards(() => current);
addEventListener('hashchange', show);
// coming back with the browser's Back button can restore an old copy, so read the last session again
addEventListener('pageshow', (e) => { if (e.persisted) { current = null; show(); } });
show();
