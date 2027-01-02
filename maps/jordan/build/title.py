#!/usr/bin/env python3
"""Paints the title scene: builds and runs title.cpp, adds the glow of low light, and saves ui/title.webp.   python3 maps/jordan/build/title.py [temporary folder]"""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gauss
here = os.path.dirname(os.path.abspath(__file__)); tmp = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(); exe, raw = os.path.join(tmp, 'title'), os.path.join(tmp, 'title.ppm')
subprocess.run(['g++', '-O3', '-march=native', '-ffast-math', '-fopenmp', os.path.join(here, 'title.cpp'), '-o', exe], check=True); subprocess.run([exe, '2400', '1000', '3', raw], check=True)
a = np.asarray(Image.open(raw), np.float32) / 255; H, W = a.shape[:2]
glow = np.stack([gauss(np.clip(a[..., i] - .62, 0, 1), 22) for i in range(3)], -1); a = 1 - (1 - a) * (1 - glow * np.array([.55, .42, .26]))   # light spills softly from the bright rock and sky
g = (a @ np.array([.3, .59, .11]))[..., None]; a = np.clip(g + (a - g) * .95, 0, 1); a = a * (1 - .10 * np.cos(np.pi * a) * np.array([1, 1, .8]))   # a little more depth between light and shade
a = a + (a - np.stack([gauss(a[..., i], 1.1) for i in range(3)], -1)) * .35
y, x = np.mgrid[0:H, 0:W]; v = np.clip(np.hypot((x / W - .52) * 1.25, (y / H - .46) * 1.05) - .42, 0, 1)[..., None]; a = a * (1 - .62 * v * np.array([.9, 1, 1.02]))
a = a + np.random.default_rng(1).normal(0, .0055, (H, W, 1))   # a grain as fine as paint, so the sky never shows steps
Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(os.path.join(here, '../ui/title.webp'), quality=86, method=6)
print('ui/title.webp', os.path.getsize(os.path.join(here, '../ui/title.webp')) // 1024, 'KB')
