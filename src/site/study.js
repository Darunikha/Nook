import { Navbar, wireNavbar } from './components/Navbar.js';

const mount = document.getElementById('siteNav');
mount.innerHTML = Navbar({ active: 'study', root: './' });
wireNavbar(mount);
