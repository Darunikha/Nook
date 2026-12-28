/* Explore: one toolbar over two views of the same cafés. #/explore is the map, #/explore/gallery the postcards,
   and #/explore/on-the-map/<slug> the map, already looking at one café. */
import { Toolbar, wireToolbar } from '../explore/Toolbar.js';
import { MapView, wireMap } from '../explore/MapView.js';
import { GalleryView, wireGallery } from '../explore/GalleryView.js';

let live = null;
function look([view = '', slug = '']) {
  const gallery = view === 'gallery';
  live.bar.view(gallery ? 'gallery' : 'map'); live.gallery.show(gallery); live.map.show(!gallery, view === 'on-the-map' ? slug : '');
  document.title = gallery ? 'Café Gallery · Nook' : 'World Map · Nook';
}

export const explore = {
  title: 'Explore · Nook',
  render: () => Toolbar() + MapView() + GalleryView(),
  mount(root, rest) {
    live = { bar: wireToolbar(root), map: wireMap(root), gallery: wireGallery(root) };
    look(rest);
    return () => { Object.values(live).forEach((v) => v.stop()); live = null; };
  },
  update: look, // moving between the two views keeps the page, its search and the 3D world as they are
};
