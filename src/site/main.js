/* The illustrated site: a small hash router over pages. To add a page, write it in pages/ and list it here.
   The first word of the address picks the page; the rest is handed to it, so #/cafe/komorebi is `cafe` with ['komorebi'].
   A page is { title, render(rest), mount?(main, rest), update?(rest), known?(rest) }. mount returns what to run on leaving;
   update means the page can follow a new address without being drawn again. */
import { Navbar, wireNavbar, setActive } from './components/Navbar.js';
import { Footer } from './components/Footer.js';
import { wirePostcards } from './components/PostcardDialog.js';
import { home } from './pages/home.js';
import { explore } from './pages/explore.js';
import { cafe } from './pages/cafe.js';
import { myCafes } from './pages/my-cafes.js';

const ROUTES = { home, explore, cafe, 'my-cafes': myCafes };
// the journal used to live at this address, so its old bookmarks go on to the Study Space
const JOURNAL = ['room', 'notes', 'timer', 'goals', 'settings', 'sounds'];

const nav = document.getElementById('nav'), main = document.getElementById('main');
const path = () => location.hash.replace(/^#\/?/, '');
let current = null, at = null, leave = null;

function show() {
  const name = path();
  if (name === 'main') { main.focus(); return; } // the skip link
  if (JOURNAL.includes(name)) { location.replace(`study.html#/${name}`); return; }
  const [head, ...rest] = name.split('/'), first = current === null, page = Object.hasOwn(ROUTES, head) && (ROUTES[head].known?.(rest) ?? true) ? head : 'home', where = page === 'home' ? 'home' : name;
  if (where === at) { scrollTo(0, 0); return; }
  const same = page === current, { title, update } = ROUTES[page];
  current = page; at = where;
  if (same && update) { scrollTo(0, 0); update(rest); return; }
  document.title = typeof title === 'function' ? title(rest) : title;
  leave?.();
  main.innerHTML = ROUTES[current].render(rest);
  leave = ROUTES[current].mount?.(main, rest);
  setActive(nav, current === 'cafe' ? 'explore' : current);
  if (first) return;
  scrollTo(0, 0);
  main.focus({ preventScroll: true });
}

nav.innerHTML = Navbar({ active: 'home' });
wireNavbar(nav);
document.getElementById('footer').innerHTML = Footer();
wirePostcards();
addEventListener('hashchange', show);
// coming back with the browser's Back button can restore an old copy, so read the last session again
addEventListener('pageshow', (e) => { if (e.persisted) { current = at = null; show(); } });
show();
