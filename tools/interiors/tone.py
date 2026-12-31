"""python tone.py <paintings folder> <café> <hue from> <hue to> <colour> <light>: turns one colour of a café's paintings towards the same colour in its exterior (hues 0-180, as in OpenCV).
The paintings as they were go to <paintings folder>/raw, and are always what it starts from, so it can be run again."""
import glob, os, shutil, sys, cv2, numpy as np
G, NAME = sys.argv[1:3]; a, b, sat, val = map(float, sys.argv[3:]); os.makedirs(f'{G}/raw', exist_ok=True)
for f in sorted(glob.glob(f'{G}/{NAME}_s[0-9][0-9].png')):
    raw = f'{G}/raw/{os.path.basename(f)}'
    if not os.path.exists(raw) or os.path.getmtime(f) > os.path.getmtime(raw) + 1 and '--again' not in os.environ.get('TONE', ''): shutil.copyfile(f, raw)
    h = cv2.cvtColor(cv2.imread(raw).astype('f4') / 255, cv2.COLOR_BGR2HSV); H, S, V = cv2.split(h); H = H / 2
    near = np.clip(1 - np.abs(H - a) / 26, 0, 1) ** .5 * np.clip((S - .04) / .12, 0, 1); near = cv2.GaussianBlur(near, (0, 0), 1.2)
    out = cv2.merge([(H + (b - a) * near) * 2, np.clip(S * (1 + (sat - 1) * near), 0, 1), np.clip(V * (1 + (val - 1) * near), 0, 1)]); cv2.imwrite(f, (cv2.cvtColor(out, cv2.COLOR_HSV2BGR) * 255).round().clip(0, 255).astype('u1')); t = os.path.getmtime(raw); os.utime(f, (t, t))
