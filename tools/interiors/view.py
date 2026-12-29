"""python view.py <painting> <café art folder> <left> <top> <right> <bottom>: trims the white border off a window view (fractions) and saves it"""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); w, h = im.size; l, t, r, b = map(float, sys.argv[3:7]); im.crop((int(l * w), int(t * h), int(r * w), int(b * h))).save(sys.argv[2] + '/view.webp', quality=86, method=6)
