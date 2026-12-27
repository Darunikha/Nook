/* Sample cafés. These places are imagined; swap `allCafes` for a real source later and keep the shape.
   {
     slug, name, city, country, countryCode, coords: [lat, lng]   where it is (the map will need coords)
     moods: [string]                                              the first one is shown on the card
     blurb, note                                                  front and back of the postcard
     hours, listen, order                                         small details on the back
     art: { name, alt, ratio: [w, h] }                            files are src/art/<name>-<width>.webp
     ink                                                          the colour of its stamp
     featured                                                     shown on the home page
   } */
const PORTRAIT = [1000, 1250], LANDSCAPE = [1500, 1000];

const cafes = [
  {
    slug: 'cafe-lilas', name: 'Café Lilas', city: 'Paris', country: 'France', countryCode: 'FR', coords: [48.886, 2.341],
    moods: ['Unhurried', 'Bright'],
    blurb: 'A corner table under the blossom, where nobody minds how long one coffee lasts.',
    note: 'The awning goes up at eight and the first madeleines are out by nine. Take the table nearest the tree. By four the light comes in sideways and the whole street turns pink.',
    hours: 'Slow mornings', listen: 'Cups, sparrows, a far-off accordion', order: 'Café crème',
    art: { name: 'paris', ratio: PORTRAIT, alt: 'A teal Paris café with a pink striped awning, balcony flowers and a blossoming tree' }, ink: '#a8606a', featured: true,
  },
  {
    slug: 'komorebi', name: 'Komorebi', city: 'Kyoto', country: 'Japan', countryCode: 'JP', coords: [35.003, 135.778],
    moods: ['Hushed', 'Focused'],
    blurb: 'An old wooden kissaten with three stools, paper screens and very little talking.',
    note: 'Named for sunlight falling through leaves. The owner pours each cup by hand and never hurries it. Bring the chapter you have been putting off; it is quiet enough here to finish.',
    hours: 'Autumn afternoons', listen: 'Water coming to the boil', order: 'Hand-poured coffee',
    art: { name: 'kyoto', ratio: PORTRAIT, alt: 'A wooden Kyoto coffee house with a tiled roof, indigo curtains, a red lantern and a maple in autumn colour' }, ink: '#b3502f', featured: true,
  },
  {
    slug: 'rain-and-pages', name: 'Rain & Pages', city: 'Edinburgh', country: 'Scotland', countryCode: 'GB', coords: [55.948, -3.196],
    moods: ['Rainy', 'Bookish'],
    blurb: 'Lamplight, full shelves and rain on the glass. Best after dark, with a long list to get through.',
    note: 'Half bookshop, half café, and all of it warm. Leave your umbrella by the door. The window seat on the right has the good lamp and a view of the castle when the cloud lifts.',
    hours: 'Wet evenings', listen: 'Rain, and pages turning', order: 'Tea and shortbread',
    art: { name: 'edinburgh', ratio: PORTRAIT, alt: 'A burgundy bookshop café glowing on a rainy Edinburgh evening, its windows lined with books' }, ink: '#5a5f86', featured: true,
  },
  {
    slug: 'casa-del-limone', name: 'Casa del Limone', city: 'Val d’Orcia', country: 'Italy', countryCode: 'IT', coords: [43.066, 11.605],
    moods: ['Golden', 'Restful'],
    blurb: 'A farmhouse terrace beneath the vines, with the hills going gold as you work.',
    note: 'You reach it by the white road with the cypress trees. Sit under the pergola, open your notebook, and look up now and then. The hills do half the thinking for you.',
    hours: 'Late afternoons', listen: 'Cicadas and a distant bell', order: 'Espresso, lemon cake',
    art: { name: 'tuscany', ratio: LANDSCAPE, alt: 'A Tuscan farmhouse terrace with a vine-covered pergola, a potted lemon tree and cypress-lined hills' }, ink: '#7d7a3c', featured: true,
  },
  {
    slug: 'thalassa', name: 'Thalassa', city: 'Naxos', country: 'Greece', countryCode: 'GR', coords: [37.106, 25.376],
    moods: ['Airy', 'Clear-headed'],
    blurb: 'Blue chairs, sea wind and bougainvillea. A good place to begin something new.',
    note: 'There is one table by the wall that everyone wants. If the little boat is out, it is free. The breeze will try to turn your pages, so borrow a pebble from the jar.',
    hours: 'Early, before the heat', listen: 'Waves below the wall', order: 'Iced coffee',
    art: { name: 'naxos', ratio: LANDSCAPE, alt: 'A white terrace on Naxos framed by pink bougainvillea, looking over the sea to blue-domed houses' }, ink: '#3c749b', featured: true,
  },
];

export const allCafes = () => cafes;
export const featuredCafes = () => cafes.filter((c) => c.featured);
export const cafeBySlug = (slug) => cafes.find((c) => c.slug === slug) || null;
