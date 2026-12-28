/* Every café in Nook. The map, the gallery, search, the postcards and the home page all read this one list.

   These places are imagined. None of them is a real business, so there are no street addresses or opening times here.
   To add a real one, give it the same shape with `verified: true` and, if you have them, `address` and `website`;
   the postcard shows those lines only for verified cafés and drops the "Imagined café" note.
   {
     slug                                       its id; never change it once people can save cafés
     name, city, country, countryCode           what is shown
     nation                                     only when the map's country has another name (Scotland is in the United Kingdom)
     continent, coords: [lat, lng]              where it stands on the map
     atmosphere: [from ATMOSPHERES], environment: [from ENVIRONMENTS]      what the filters look at
     moods: [string]                            the handwritten words; the first is on the card
     blurb, note                                front and back of the postcard
     hours, listen, order                       small details on the back: a time of day, never opening hours
     art: { name, alt, ratio: [w, h] }          files are src/art/<name>-<width>.webp
     ink                                        the colour of its stamp
     featured                                   shown on the home page
   } */
export const CONTINENTS = ['Europe', 'Asia', 'Africa', 'North America', 'South America', 'Oceania'];
export const ATMOSPHERES = ['Cozy', 'Quiet', 'Rainy day', 'Bookish', 'Nature-inspired', 'Seaside', 'Romantic', 'Lively', 'Minimalist'];
export const ENVIRONMENTS = ['Indoor', 'Outdoor', 'Garden', 'Window seating'];

const PORTRAIT = [1000, 1250], LANDSCAPE = [1500, 1000];

const cafes = [
  {
    slug: 'cafe-lilas', name: 'Café Lilas', city: 'Paris', country: 'France', countryCode: 'FR', coords: [48.886, 2.341],
    continent: 'Europe', atmosphere: ['Romantic', 'Lively'], environment: ['Outdoor', 'Window seating'],
    moods: ['Unhurried', 'Bright'],
    blurb: 'A corner table under the blossom, where nobody minds how long one coffee lasts.',
    note: 'The awning goes up at eight and the first madeleines are out by nine. Take the table nearest the tree. By four the light comes in sideways and the whole street turns pink.',
    hours: 'Slow mornings', listen: 'Cups, sparrows, a far-off accordion', order: 'Café crème',
    art: { name: 'paris', ratio: PORTRAIT, alt: 'A corner café in Paris with a teal shopfront, a pink striped awning, a balcony full of geraniums and a blossoming tree' }, ink: '#a8606a', featured: true,
  },
  {
    slug: 'komorebi', name: 'Komorebi', city: 'Kyoto', country: 'Japan', countryCode: 'JP', coords: [35.003, 135.778],
    continent: 'Asia', atmosphere: ['Quiet', 'Minimalist', 'Nature-inspired'], environment: ['Indoor', 'Garden'],
    moods: ['Hushed', 'Focused'],
    blurb: 'An old wooden kissaten with three stools, paper screens and very little talking.',
    note: 'Named for sunlight falling through leaves. The owner pours each cup by hand and never hurries it. Bring the chapter you have been putting off; it is quiet enough here to finish.',
    hours: 'Autumn afternoons', listen: 'Water coming to the boil', order: 'Hand-poured coffee',
    art: { name: 'kyoto', ratio: PORTRAIT, alt: 'A dark cedar coffee house in Kyoto with tiled eaves, an indigo curtain, a red lantern and an orange maple' }, ink: '#b3502f', featured: true,
  },
  {
    slug: 'rain-and-pages', name: 'Rain & Pages', city: 'Edinburgh', country: 'Scotland', countryCode: 'GB', coords: [55.948, -3.196],
    nation: 'United Kingdom', continent: 'Europe', atmosphere: ['Cozy', 'Rainy day', 'Bookish'], environment: ['Indoor', 'Window seating'],
    moods: ['Rainy', 'Bookish'],
    blurb: 'Lamplight, full shelves and rain on the glass. Best after dark, with a long list to get through.',
    note: 'Half bookshop, half café, and all of it warm. Leave your umbrella by the door. The window seat on the right has the good lamp and a view of the castle when the cloud lifts.',
    hours: 'Wet evenings', listen: 'Rain, and pages turning', order: 'Tea and shortbread',
    art: { name: 'edinburgh', ratio: PORTRAIT, alt: 'A burgundy bookshop café in a grey stone house in Edinburgh, its windows full of books and golden light on wet cobbles' }, ink: '#5a5f86', featured: true,
  },
  {
    slug: 'casa-del-limone', name: 'Casa del Limone', city: 'Val d’Orcia', country: 'Italy', countryCode: 'IT', coords: [43.066, 11.605],
    continent: 'Europe', atmosphere: ['Nature-inspired', 'Romantic', 'Quiet'], environment: ['Outdoor', 'Garden'],
    moods: ['Golden', 'Restful'],
    blurb: 'A farmhouse terrace beneath the vines, with the hills going gold as you work.',
    note: 'You reach it by the white road with the cypress trees. Sit under the pergola, open your notebook, and look up now and then. The hills do half the thinking for you.',
    hours: 'Late afternoons', listen: 'Cicadas and a distant bell', order: 'Espresso, lemon cake',
    art: { name: 'tuscany', ratio: LANDSCAPE, alt: 'A honey-coloured stone farmhouse café in Tuscany with roses round the door, checked tablecloths, a vine pergola and a lemon tree' }, ink: '#7d7a3c', featured: true,
  },
  {
    slug: 'thalassa', name: 'Thalassa', city: 'Naxos', country: 'Greece', countryCode: 'GR', coords: [37.106, 25.376],
    continent: 'Europe', atmosphere: ['Seaside', 'Minimalist'], environment: ['Outdoor'],
    moods: ['Airy', 'Clear-headed'],
    blurb: 'Blue chairs, sea wind and bougainvillea. A good place to begin something new.',
    note: 'There is one table by the wall that everyone wants. If the little boat is out, it is free. The breeze will try to turn your pages, so borrow a pebble from the jar.',
    hours: 'Early, before the heat', listen: 'Waves below the wall', order: 'Iced coffee',
    art: { name: 'naxos', ratio: LANDSCAPE, alt: 'A whitewashed café on Naxos with a blue door, blue chairs and a reed pergola covered in pink bougainvillea, beside the sea' }, ink: '#3c749b', featured: true,
  },
  {
    slug: 'hlyja', name: 'Hlýja', city: 'Reykjavik', country: 'Iceland', countryCode: 'IS', coords: [64.147, -21.942],
    continent: 'Europe', atmosphere: ['Cozy', 'Quiet'], environment: ['Indoor', 'Window seating'],
    moods: ['Snowed-in', 'Glowing'],
    blurb: 'A blue iron house with every lamp lit, and snow piling up on the sill.',
    note: 'The name means warmth, and they take it seriously. Hang your coat by the stove and claim the window on the left. On clear nights someone will tap the glass and point at the sky.',
    hours: 'Dark afternoons', listen: 'Boots on the step, a kettle', order: 'Hot cocoa',
    art: { name: 'reykjavik', ratio: PORTRAIT, alt: 'A blue corrugated-iron café in Reykjavik with a red door and snow on its roof, under the northern lights' }, ink: '#457485',
  },
  {
    slug: 'mua-nho', name: 'Mưa Nhỏ', city: 'Hanoi', country: 'Vietnam', countryCode: 'VN', coords: [21.034, 105.85],
    continent: 'Asia', atmosphere: ['Rainy day', 'Lively', 'Cozy'], environment: ['Indoor', 'Outdoor', 'Window seating'],
    moods: ['Drizzly', 'Humming'],
    blurb: 'A tall yellow house in the Old Quarter, made for watching small rain.',
    note: 'Take a low stool out front while it is dry, and run upstairs when it is not. The coffee drips slowly on purpose. By the time it is ready you will have found your first sentence.',
    hours: 'The first drops of rain', listen: 'Scooters, then rain on tin', order: 'Egg coffee',
    art: { name: 'hanoi', ratio: PORTRAIT, alt: 'A weathered yellow corner house café in Hanoi with green shutters, balconies of ferns, silk lanterns and a bicycle' }, ink: '#a9772c',
  },
  {
    slug: 'gulab', name: 'Gulab', city: 'Jaipur', country: 'India', countryCode: 'IN', coords: [26.924, 75.827],
    continent: 'Asia', atmosphere: ['Romantic', 'Lively'], environment: ['Indoor', 'Window seating'],
    moods: ['Rosy', 'Spiced'],
    blurb: 'Pink walls, marigold strings and cardamom in the air from morning to dusk.',
    note: 'Every window here was built for looking out without being seen, which is also ideal for studying. The tea arrives in clay cups. The marigolds are changed before breakfast.',
    hours: 'The pink hour', listen: 'Bangles, birds, a brass bell', order: 'Masala chai',
    art: { name: 'jaipur', ratio: PORTRAIT, alt: 'A rose-pink Jaipur café with a carved lattice balcony, a teal door, a saffron striped canopy and marigold garlands' }, ink: '#b0596a',
  },
  {
    slug: 'hoshino', name: 'Hoshino', city: 'Tokyo', country: 'Japan', countryCode: 'JP', coords: [35.665, 139.668],
    continent: 'Asia', atmosphere: ['Cozy', 'Quiet', 'Bookish'], environment: ['Indoor', 'Window seating'],
    moods: ['Late-night', 'Lamplit'],
    blurb: 'One lit window down a side street, open for whoever is still awake.',
    note: 'The trains have stopped and the street belongs to cats. Two lanterns mean there is a seat. The owner keeps a shelf of novels that other people finished here, with dates pencilled inside.',
    hours: 'After ten at night', listen: 'A record, turned low', order: 'Dark roast, milk pudding',
    art: { name: 'tokyo', ratio: PORTRAIT, alt: 'A tiny wooden coffee house in Tokyo at night, its windows glowing amber over potted plants and a waiting cat' }, ink: '#4e5a8c',
  },
  {
    slug: 'the-last-page', name: 'The Last Page', city: 'New York', country: 'United States', countryCode: 'US', coords: [40.73, -73.997],
    continent: 'North America', atmosphere: ['Bookish', 'Lively', 'Cozy'], environment: ['Indoor', 'Outdoor', 'Window seating'],
    moods: ['Bookish', 'Busy'],
    blurb: 'A brownstone corner with books to the ceiling and a table under the plane tree.',
    note: 'People come in for five minutes and leave with a novel. Sit by the fire escape side if you need to concentrate, or out front if you would like to be distracted by dogs.',
    hours: 'Autumn mornings', listen: 'Footsteps, pages, one saxophone', order: 'Filter coffee, a refill',
    art: { name: 'newyork', ratio: PORTRAIT, alt: 'A red-brick New York bookshop café with a deep green shopfront, fire escapes and a golden autumn tree' }, ink: '#4f6e5e',
  },
  {
    slug: 'la-jacaranda', name: 'La Jacaranda', city: 'Mexico City', country: 'Mexico', countryCode: 'MX', coords: [19.35, -99.162],
    continent: 'North America', atmosphere: ['Lively', 'Nature-inspired'], environment: ['Indoor', 'Outdoor', 'Garden'],
    moods: ['Colourful', 'Sunny'],
    blurb: 'A cobalt house under a purple tree, with sweet bread cooling by the door.',
    note: 'In spring the pavement turns violet and nobody sweeps it. Choose a pastry with the tongs, carry it out on the tin tray, and let the paper flags do the talking.',
    hours: 'Late breakfast', listen: 'Paper flags in the wind', order: 'Café de olla, pan dulce',
    art: { name: 'mexico', ratio: PORTRAIT, alt: 'A cobalt blue café in Mexico City with painted tiles, cacti on the roof and a purple jacaranda' }, ink: '#7c5fa6',
  },
  {
    slug: 'riad-nour', name: 'Riad Nour', city: 'Marrakech', country: 'Morocco', countryCode: 'MA', coords: [31.629, -7.989],
    continent: 'Africa', atmosphere: ['Quiet', 'Romantic'], environment: ['Outdoor', 'Garden'],
    moods: ['Shaded', 'Still'],
    blurb: 'A tiled courtyard with one small fountain, hidden behind a very plain door.',
    note: 'You would never guess it from the street. The walls keep the heat out and the noise too. Tea is poured from a great height, and the fountain covers the sound of your thinking.',
    hours: 'The hot hours', listen: 'Water falling on tile', order: 'Mint tea, orange cake',
    art: { name: 'marrakech', ratio: LANDSCAPE, alt: 'A rose-walled Marrakech courtyard café with carved white arches, lanterns, a tiled floor and a small fountain' }, ink: '#2f7a78',
  },
  {
    slug: 'protea', name: 'Protea', city: 'Cape Town', country: 'South Africa', countryCode: 'ZA', coords: [-33.95, 18.378],
    continent: 'Africa', atmosphere: ['Seaside', 'Nature-inspired'], environment: ['Outdoor'],
    moods: ['Wide-open', 'Fresh'],
    blurb: 'Striped parasols, a flat-topped mountain, and a whole bay to look at.',
    note: 'Watch the cloud pour over the mountain like milk. The locals call it the tablecloth. When it comes down you have about an hour before you will want a jumper.',
    hours: 'Clear mornings', listen: 'Gulls and halyards', order: 'Flat white, rusks',
    art: { name: 'capetown', ratio: LANDSCAPE, alt: 'A white gabled café with a thatched roof in Cape Town, its tables under striped parasols, with Table Mountain behind' }, ink: '#b5586a',
  },
  {
    slug: 'cedar-and-salt', name: 'Cedar & Salt', city: 'Vancouver', country: 'Canada', countryCode: 'CA', coords: [49.283, -123.121],
    continent: 'North America', atmosphere: ['Nature-inspired', 'Quiet', 'Cozy'], environment: ['Indoor', 'Outdoor', 'Window seating'],
    moods: ['Woodsy', 'Steady'],
    blurb: 'A cedar cabin at the edge of the pines, with the mountains for company.',
    note: 'Moss on the roof, smoke from the chimney, and a long table that faces the trees. It smells of sawdust and toast. Bring the big task; the mountains make it look smaller.',
    hours: 'Misty mornings', listen: 'Woodsmoke, a raven', order: 'Pour-over, maple toast',
    art: { name: 'vancouver', ratio: PORTRAIT, alt: 'A red cedar cabin café near Vancouver with a mossy green roof, a deep porch and tall firs' }, ink: '#4f6f63',
  },
  {
    slug: 'el-ultimo-tango', name: 'El Último Tango', city: 'Buenos Aires', country: 'Argentina', countryCode: 'AR', coords: [-34.621, -58.373],
    continent: 'South America', atmosphere: ['Romantic', 'Lively'], environment: ['Indoor', 'Outdoor'],
    moods: ['Swaying', 'Nostalgic'],
    blurb: 'Dark red wood, tall windows, and a song you almost remember.',
    note: 'The mirrors have gone cloudy and the waiters know everyone. Order one coffee and stay for three hours. It is considered polite.',
    hours: 'Long afternoons', listen: 'An old song through the wall', order: 'Cortado, medialunas',
    art: { name: 'buenosaires', ratio: PORTRAIT, alt: 'A grand corner café in Buenos Aires with a slate dome, geranium balconies and a burgundy striped awning' }, ink: '#8f3f45',
  },
  {
    slug: 'buna-bet', name: 'Buna Bet', city: 'Addis Ababa', country: 'Ethiopia', countryCode: 'ET', coords: [9.01, 38.761],
    continent: 'Africa', atmosphere: ['Nature-inspired', 'Quiet', 'Cozy'], environment: ['Indoor', 'Outdoor', 'Garden'],
    moods: ['Grounded', 'Slow'],
    blurb: 'A thatched coffee house in a garden, where every pot is roasted and poured by hand.',
    note: 'Coffee started in these hills, so nobody rushes it. The beans are roasted in front of you and passed round to smell. There are always three cups. The third one is for luck.',
    hours: 'Three cups’ worth', listen: 'Beans crackling in the pan', order: 'Coffee from the clay pot',
    art: { name: 'addis', ratio: LANDSCAPE, alt: 'A round thatched coffee house in a garden in Addis Ababa, with a clay coffee pot on a low table and an acacia behind' }, ink: '#8a7434',
  },
  {
    slug: 'mar-de-flores', name: 'Mar de Flores', city: 'Cartagena', country: 'Colombia', countryCode: 'CO', coords: [10.424, -75.55],
    continent: 'South America', atmosphere: ['Seaside', 'Romantic', 'Lively'], environment: ['Indoor', 'Outdoor', 'Window seating'],
    moods: ['Blooming', 'Breezy'],
    blurb: 'A coral house with a balcony so full of flowers you can hardly find the railing.',
    note: 'Sit where the breeze comes round the corner from the sea. Petals will land in your notebook. Press one between the pages and you will always know where you wrote them.',
    hours: 'Before the midday sun', listen: 'Hooves, waves, a street singer', order: 'Tinto, coconut sweets',
    art: { name: 'cartagena', ratio: PORTRAIT, alt: 'A coral pink café in Cartagena with turquoise doors and a wooden balcony covered in bougainvillea' }, ink: '#c0567c',
  },
  {
    slug: 'salt-light', name: 'Salt Light', city: 'Sydney', country: 'Australia', countryCode: 'AU', coords: [-33.852, 151.211],
    continent: 'Oceania', atmosphere: ['Seaside', 'Minimalist'], environment: ['Outdoor'],
    moods: ['Salty', 'Sunlit'],
    blurb: 'White railings, a eucalyptus for shade, and sails going past all day.',
    note: 'Get here before the ferries fill up. The light bounces off the harbour and onto the ceiling, so the whole place seems to move a little. Sunglasses are encouraged. Deadlines are not.',
    hours: 'First ferry', listen: 'Ferry horns, rigging', order: 'Iced long black',
    art: { name: 'sydney', ratio: LANDSCAPE, alt: 'A sandstone and timber harbour café in Sydney with a blue striped awning, white railings and the bridge in the distance' }, ink: '#33758f',
  },
  {
    slug: 'little-lane', name: 'Little Lane', city: 'Melbourne', country: 'Australia', countryCode: 'AU', coords: [-37.816, 144.964],
    continent: 'Oceania', atmosphere: ['Lively', 'Cozy'], environment: ['Indoor', 'Outdoor'],
    moods: ['Bustling', 'Bright'],
    blurb: 'Down a bluestone lane, under a net of lights, behind very good coffee.',
    note: 'You will walk past it once. Look for the mural and the queue. The tables are small and the talk is loud, and somehow it is still the best place in the city to finish something.',
    hours: 'Mid-morning', listen: 'Milk steaming, trams nearby', order: 'Flat white',
    art: { name: 'melbourne', ratio: PORTRAIT, alt: 'A brick laneway café in Melbourne with a teal front, a striped awning and strings of lights' }, ink: '#4a7d78',
  },
  {
    slug: 'alpenglow', name: 'Alpenglow', city: 'Queenstown', country: 'New Zealand', countryCode: 'NZ', coords: [-45.031, 168.663],
    continent: 'Oceania', atmosphere: ['Nature-inspired', 'Cozy', 'Quiet'], environment: ['Outdoor', 'Garden'],
    moods: ['Crisp', 'Clear'],
    blurb: 'A timber deck by the lake, a small fire, and mountains that turn pink at dusk.',
    note: 'Blankets are in the basket by the steps. Work until the peaks change colour, then stop, because no one gets anything done during that part.',
    hours: 'Last light', listen: 'The fire, and lake water', order: 'Hot chocolate',
    art: { name: 'queenstown', ratio: LANDSCAPE, alt: 'A stone and timber lodge café beside the lake in Queenstown, with a fire bowl, lupins and pink evening mountains' }, ink: '#6d6a9c',
  },
];

export const allCafes = () => cafes;
export const featuredCafes = () => cafes.filter((c) => c.featured);
export const cafeBySlug = (slug) => cafes.find((c) => c.slug === slug) || null;
/** The country as the map knows it. */
export const nationOf = (cafe) => cafe.nation || cafe.country;
