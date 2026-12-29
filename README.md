# Nook

*Find your little corner of the world.* Nook is an illustrated world of cafés to explore and study in. It is being built in parts; parts 1 (the home page) and 2 (Explore) are done.

- **Home** (`index.html`): the painted café street, five featured cafés as postcards you can turn over, and a "Continue your journey" ticket that shows your last study session.
- **Explore**: a miniature 3D world you can turn, zoom and click (`#/explore`), and the same cafés as a postcard gallery (`#/explore/gallery`). Search and filters are shared by both.
- **Inside a café** (`#/cafe/<slug>/inside`): walk into a painted 3D room, look around, change the light and choose a seat. Café Lilas, Komorebi and Rain & Pages are open. The chosen seat is kept in `nook.seat.v1` for the Study Space, and visits in `nook.visits.v1`. Cafés without an interior keep their front door (`#/cafe/<slug>`).
- **My Cafés**: saved cafés, and a passport that is still blank until cafés can be visited.
- **Study Space** (`study.html`): the study journal described below.

## How the site is organised

| Where | What |
| --- | --- |
| `src/site/tokens.css` | Colours, type and spacing shared by every page |
| `src/site/main.js` | The router. Add a page in `src/site/pages/` and list it there |
| `src/site/components/` | Navbar, HeroSection, IllustratedCafeStreet, FeaturedCafeCard, ContinueJourneySection, Footer and others |
| `src/site/data/cafes.js` | Every café, all imagined for now. The comment at the top shows how to add a real, verified one |
| `src/site/data/search.js`, `favourites.js` | Search and filters shared by the map and gallery; saved cafés |
| `src/site/explore/` | The Explore toolbar, map, gallery, and the 3D world itself (`world3d.js`) |
| `src/site/data/scenery.json` | What stands on the map and where: `[piece, longitude, latitude, height]`. Run `world/1_land.py` again after moving things so their shadows follow |
| `src/site/data/journey.js` | Reads the last study session and last café visited |
| `src/site/interiors/room.js` | Draws any café interior: camera, light, rain, leaves, seats. Which room and which moods come from `src/site/data/interiors.js`; the page around it is `src/site/pages/inside.js` |
| `src/art/cafes/` | The painted rooms, packed by `tools/interiors` (how to add one is in its README) |
| `src/site/street3d.js` | The home page street in 3D (three.js): the painting itself, laid over real relief. Falls back to the flat picture without WebGL |
| `tools/illustrations/street3d/` | How the painting was cut into 3D pieces |
| `tools/illustrations/world/` | How the map was made: `1_land.py` paints land, sea and relief from Natural Earth country shapes (public domain); `2_scenery.py` packs the trees, landmarks and little cafés |
| `tools/illustrations/cafes/` | How the twenty café pictures and their map miniatures were painted (FLUX.2 klein, an open image model, run locally) |
| `src/art/` | Illustrations. The cafés come from `tools/illustrations/cafes/`; the rest are made by `python tools/illustrations/render.py` (needs Pillow, numpy and Chrome) |

## The Study Space

A scrapbook study journal. The left page holds today: a focus timer and your goals. The right page is for notes. Divider tabs open the other spreads.

- **Timer:** 25, 50 or 5 minutes, with pause and reset. Pick what you are studying, or add your own subjects. A soft chime marks the end of a session, and the next one (break or focus) is set up for you. The **Pomodoro** tab has a ring with a little seedling that sprouts, grows a bud and blooms as you focus. Count down (15, 25, 45 or 60 minutes, plus a 5 minute break) or count up and press Finish. Each finished session presses a flower in your garden, coloured by subject. **Your hours** on the right page shows a day, week, month or year, filtered by subject.
- **Study Room card:** a candle with a face sits big in the middle of a ring, like the seedling on the Pomodoro tab. It lights when you start, burns down as the session goes and goes out with a wisp of smoke at the end. On breaks it becomes a steaming cup of tea. Today's pressed flowers sit under it.
- **Goals:** up to 12 a day. Each day starts with a fresh list. The **Study Goals** tab adds Looking back: this week's progress, a streak, the last seven days and recent days' goals.
- **Notes:** titled pages that save as you type, with a contents list under My Notes.
- **Photos:** add pictures of your notes to a page (button, drag and drop, or paste) then open them with "view photo" to read them large. They are stored in this browser (IndexedDB) and are not part of the text export.
- **Write up as a document:** Claude reads the photos on a page and writes an organised document you can edit, copy or download as a Word file. This sends those photos to Claude and works only when the app is opened as a published Claude artifact.
- **Lock screen:** the first visit shows the journal's cover, where you can set a name and password (or skip). You also get a recovery code, shown once: if you forget the password, the code lets you set a new one without losing anything. The password and code are hashed with PBKDF2 and stay in this browser. The lock stops casual opening but does not encrypt your notes. Lock now, make a new recovery code, or remove the password under Settings > Privacy.
- **Settings:** default session length, reduce motion, session chime, copy or export your notes, clear the notebook.
- **Study sounds** (under More): rain, fire, wind and a ticking clock, generated in the browser.

Shortcuts: Space starts or pauses the timer (when you're not typing); Alt + ←/→ turns note pages.

Notes, goals, focus minutes and settings are saved in this browser (localStorage). Nothing is sent anywhere unless you ask for photos to be written up. The pages load their fonts from Google Fonts.

## Run it

You'll need [Node.js](https://nodejs.org) installed.

```bash
npm install
npm run dev
```

Then open the address it prints, usually http://localhost:5173.

## Build it

```bash
npm run build
```

This makes a static site in `dist/` that you can host anywhere.
