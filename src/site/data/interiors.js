/* The cafés you can walk into, keyed by the slug in cafes.js (names, places and words stay there).
   To open another one: build and paint its room with tools/interiors, which fills src/art/cafes/<folder>, and add a line here.
     folder     its files in src/art/cafes
     door       where the front door is in the café's own painting, as fractions from the top left
     light      the two moods its visitor can choose between; the first is what you walk into. `evening` 0 is day, 1 is lamplight
     beams      how strongly the sun shows in the air
     rain       true if it rains outside
     snow       if it snows outside: the floor of the house it must keep out of, x from, x to, z from, z to, in metres
     fall       what comes down outside in the room's own scene too (petals or rain), and dry the floor it must keep out of, as for snow
     aurora     how much the greens in the painted sky shimmer, and shine after dark, 0 to 1
     lit        how much the warm lights painted outside (shop windows, street lamps) keep glowing after dark, 0 to 1
     fire       where a fire burns: x, y, z, then how wide and how tall, in metres; a list of these for more than one
     mist       the paper colour far away
     view       which way the painted view outside is centred, and how wide it reaches, in degrees (0 is north, 90 is east)
     leaves     which sheet of painted leaves it uses (sprigs when left out)
     pen        how the last touch of ink is drawn: line, shade, deep, rich (see interiors/ink.js)
     hangings   cloths and scrolls hung in the painted room: image (in its folder), where, how large, turn in degrees, cloth if it stirs
     stands     true if there is a painting of the view all round from every seat (stand-0 is the entrance; see interiors/stand.js)
     loose      how far things lean from straight, in metres
     lamplight  how much the lamps glow by day; haze is the paleness of the air outside
     outside    the café seen from its street, a second scene with the same settings; you arrive there and walk in.
                fall is what comes down outside (petals or rain), turn and up how far you can look round, in degrees
     fold       the street at the painting's foot carries on down to the kerb, instead of running out into paper
     ground     when there is a painted piece of paving (ground.webp) that carries the street on below the painting: how wide it is, in metres
     horizon    how far up that painting eye level is, from 0 at its foot to 1 at its top */
export const INTERIORS = {
  'cafe-lilas': {
    folder: 'lilas', door: [.575, .7], beams: .5, rain: false, mist: '#fbf3e4', view: [112, 112], horizon: .27, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Afternoon sun', evening: 0 }, { name: 'Early evening', evening: 1 }],
  },
  komorebi: {
    folder: 'komorebi', door: [.41, .69], beams: .4, rain: false, mist: '#f8f3e2', view: [-35, 125], horizon: .5, haze: .08, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Soft daylight', evening: 0 }, { name: 'Lantern light', evening: 1 }],
  },
  'rain-and-pages': {
    folder: 'rain', door: [.265, .69], beams: 0, rain: true, lit: .9, fire: [3.4, .2, -.25, .56, .44], mist: '#c9d0d0', view: [0, 100], horizon: .29, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Rainy afternoon', evening: .3 }, { name: 'Rainy evening', evening: 1 }],
  },
  'casa-del-limone': {
    folder: 'limone', leaves: 'sprigs-travel', door: [.36, .62], beams: .5, rain: false, mist: '#fdf6e3', view: [54, 112], horizon: .55, haze: .12, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Golden afternoon', evening: 0 }, { name: 'Lamplit evening', evening: 1 }],
  },
  thalassa: {
    folder: 'thalassa', leaves: 'sprigs-travel', door: [.405, .54], beams: .35, rain: false, mist: '#f3f8fa', view: [40, 118], horizon: .465, haze: .06, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Bright morning', evening: 0 }, { name: 'Blue evening', evening: 1 }],
  },
  hlyja: {
    folder: 'hlyja', leaves: 'sprigs-travel', door: [.455, .66], beams: 0, rain: false, snow: [-.1, 6.72, -7.4, .3], aurora: 1, lit: .9, mist: '#4a62b4', view: [108, 118], horizon: .33, haze: 0, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Snowy dusk', evening: .25 }, { name: 'Northern lights', evening: 1 }],
  },
  'mua-nho': {
    folder: 'mua', leaves: 'sprigs-asia', door: [.37, .71], beams: 0, rain: true, fall: 'rain', dry: [-.1, 8.75, -7.2, .36], lit: .5, fold: true, mist: '#e6ebe7', view: [104, 118], horizon: .2, haze: .1, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Small rain', evening: 0 }, { name: 'Lantern evening', evening: 1 }],
  },
  gulab: {
    folder: 'gulab', leaves: 'sprigs-asia', door: [.345, .68], beams: .45, rain: false, lit: .4, fold: true, mist: '#fbeee2', view: [74, 118], horizon: .23, haze: .08, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'The pink hour', evening: 0 }, { name: 'Brass lamplight', evening: 1 }],
  },
  hoshino: {
    folder: 'hoshino', leaves: 'sprigs-asia', door: [.273, .68], beams: 0, rain: false, lit: 1, mist: '#263469', view: [104, 118], horizon: .26, haze: 0, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Lamplit', evening: .2 }, { name: 'Long after midnight', evening: 1 }],
  },
  'el-ultimo-tango': {
    folder: 'tango', leaves: 'sprigs-south', door: [.185, .67], beams: .3, rain: false, lit: .7, fold: true, mist: '#fbe9d0', view: [74, 118], horizon: .2, haze: .08, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Late golden afternoon', evening: 0 }, { name: 'Chandeliers', evening: 1 }],
  },
  'la-jacaranda': {
    folder: 'jacaranda', leaves: 'sprigs-south', door: [.34, .62], beams: .45, rain: false, fall: 'petals', dry: [-.3, 7.25, -7, .3], lit: .5, fold: true, mist: '#eaf1fb', view: [74, 118], horizon: .22, haze: .06, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Blossom morning', evening: 0 }, { name: 'Star lanterns', evening: 1 }],
  },
  'riad-nour': {
    folder: 'riad', leaves: 'sprigs-south', door: [.51, .62], beams: 0, rain: false, lit: .2, fold: true, mist: '#dce8f2', view: [180, 130], horizon: -.53, haze: .1, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Courtyard light', evening: 0 }, { name: 'Brass lanterns', evening: 1 }],
  },
  'the-last-page': {
    folder: 'lastpage', leaves: 'sprigs-north', door: [.215, .75], beams: .4, rain: false, lit: .7, fold: true, mist: '#fbe9d6', view: [74, 118], horizon: .2, haze: .08, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Golden afternoon', evening: 0 }, { name: 'Reading lamps', evening: 1 }],
  },
  protea: {
    folder: 'protea', leaves: 'sprigs-north', door: [.51, .75], beams: .4, rain: false, lit: .25, fold: true, mist: '#e6f1f8', view: [86, 118], horizon: .43, haze: .05, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Clear bay morning', evening: 0 }, { name: 'Basket lamps', evening: 1 }],
  },
  'cedar-and-salt': {
    folder: 'cedar', leaves: 'sprigs-north', door: [.48, .6], beams: .35, rain: false, lit: .3, fold: true, fire: [.24, .17, -2.95, .6, .46], mist: '#e9ecea', view: [84, 118], horizon: .42, haze: .1, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Misty morning', evening: 0 }, { name: 'Firelight', evening: 1 }],
  },
  'buna-bet': {
    folder: 'buna', leaves: 'sprigs-sun', door: [.39, .6], beams: .4, rain: false, lit: .2, fold: true, mist: '#eaf2ea', view: [84, 118], horizon: .3, haze: .08, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Garden morning', evening: 0 }, { name: 'Basket lamps', evening: 1 }],
  },
  'mar-de-flores': {
    folder: 'flores', ground: 2.6, leaves: 'sprigs-sun', door: [.395, .71], beams: .4, rain: false, lit: .4, fold: true, mist: '#e6f2f8', view: [78, 118], horizon: .25, haze: .06, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Before the midday sun', evening: 0 }, { name: 'Basket lamps', evening: 1 }],
  },
  'salt-light': {
    folder: 'salt', leaves: 'sprigs-sun', door: [.73, .57], beams: .35, rain: false, lit: .2, mist: '#eef5f9', view: [135, 150], horizon: .44, haze: .03, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Harbour morning', evening: 0 }, { name: 'After the last ferry', evening: 1 }],
  },
  'little-lane': {
    folder: 'lane', ground: 2.4, leaves: 'sprigs-north', door: [.265, .68], beams: .35, rain: false, lit: .9, fold: true, mist: '#eef1f2', view: [78, 118], horizon: .27, haze: .05, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Mid-morning', evening: 0 }, { name: 'Under the lights', evening: 1 }],
  },
  'alpenglow': {
    folder: 'alpen', leaves: 'sprigs-north', door: [.442, .62], beams: .3, rain: false, lit: .5, fire: [[1.95, .17, -6.74, .6, .46], [10.35, .36, -3.35, .62, .56]], mist: '#fbe3e2', view: [80, 128], horizon: .43, haze: .04, loose: 0, stands: true, pen: { line: 0, shade: .25, deep: 0, rich: 0 },
    light: [{ name: 'Last light', evening: 0 }, { name: 'Fire and lamps', evening: 1 }],
  },
};
export const hasInterior = (slug) => Object.hasOwn(INTERIORS, slug);
/** The address behind "Enter Café": straight inside where there is an inside, otherwise the front door. */
export const enterHref = (slug) => `#/cafe/${slug}${hasInterior(slug) ? '/inside' : ''}`;
