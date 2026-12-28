"""Paint Nook's illustrations and write web-sized images to src/art/.

    python tools/illustrations/render.py            all scenes
    python tools/illustrations/render.py paris      just one
    python tools/illustrations/render.py street     the hero, from street-source.png

Needs Pillow, numpy and Google Chrome.
"""
import pathlib, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parents[1] / "src" / "art"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
SIZES = {"paris": (1000, 1250), "kyoto": (1000, 1250), "edinburgh": (1000, 1250), "tuscany": (1500, 1000),
         "naxos": (1500, 1000), "seat": (1100, 800), "rooftops": (2400, 400)}
SIZES |= {n: (1000, 1250) for n in ("reykjavik", "hanoi", "jaipur", "tokyo", "newyork", "mexico", "vancouver", "buenosaires", "cartagena", "melbourne")}
SIZES |= {n: (1500, 1000) for n in ("marrakech", "capetown", "sydney", "queenstown", "addis")}
# landmarks for the world map: kept as plain sheets, world/2_scenery.py cuts them out
SHEETS = {"pyramids": (720, 500), "taj": (800, 600), "clock": (360, 790)}


def scene(name):
    w, h = (SIZES | SHEETS)[name]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        shot = pathlib.Path(tmp) / "shot.png"
        subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", f"--user-data-dir={tmp}/profile", f"--window-size={w},{h}",
                        "--force-device-scale-factor=1", "--virtual-time-budget=60000", f"--screenshot={shot}",
                        f"{(HERE / 'paint.html').as_uri()}?scene={name}"], check=True, capture_output=True, timeout=600)
        im = Image.open(shot).convert("RGB")
    if name in SHEETS:
        (HERE / "world" / "sheets").mkdir(exist_ok=True)
        im.save(HERE / "world" / "sheets" / f"{name}.png")
        return print(name, "sheet")
    save(im, name, (w, w * 11 // 20) if name != "rooftops" else (w, w // 2))


def noise(h, w, cell, rng):
    g = rng.random((h // cell + 3, w // cell + 3)).astype("float32")
    return np.asarray(Image.fromarray(g).resize(((w // cell + 3) * cell, (h // cell + 3) * cell), Image.BICUBIC))[:h, :w]


def street():
    """Turn the paper white so it takes the page's own colour, and let the cut-off foot of the picture run out like a brush."""
    a = np.asarray(Image.open(HERE / "street-source.png").convert("RGB")).astype("float32")
    h, w, _ = a.shape
    paper = np.median(np.concatenate([a[200:600, :50].reshape(-1, 3), a[200:600, -50:].reshape(-1, 3)]), axis=0)
    a = np.clip(a / (paper - 4) * 255, 0, 255)
    rng = np.random.default_rng(5)
    n = noise(h, w, 60, rng) * .6 + noise(h, w, 22, rng) * .3 + noise(h, w, 8, rng) * .1
    y = np.arange(h)[:, None]
    limit = h - 6 - n * 46
    keep = np.clip((limit - y) / 3, 0, 1)[..., None]
    a = 255 * (1 - keep) + a * keep
    im = Image.fromarray(a.astype("uint8"))
    big = im.resize((2064, 1152), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
    save(big, "street", (2064, 1376, 800))


def save(im, name, widths):
    OUT.mkdir(parents=True, exist_ok=True)
    for w in widths:
        r = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        p = OUT / f"{name}-{w}.webp"
        r.save(p, quality=80, method=6)
        print(p.name, p.stat().st_size // 1024, "KB")


for n in sys.argv[1:] or ["street", *SIZES, *SHEETS]:
    street() if n == "street" else scene(n)
