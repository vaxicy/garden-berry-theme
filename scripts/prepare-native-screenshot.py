#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic redaction of the real installed Chrome screenshot.

Follows THEME-PREFERENCES.md: keep the real browser frame and native layout,
cover personal items with matching solid fills, copy the page avatar row by row
from a clean neighbour, then adapt the whole image to 1280x800 by a slight
stretch — no letterbox bars, no HTML mockup, no AI redraw.

Calibrated for the user's 1080x643 capture:
  tab strip y=0..30, antialiased edge y=31, toolbar y=32..65
  bookmark bar y=66..95, toolbar colour #C6C954
  page #E9F1C8
"""
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r"C:\Users\16704\AppData\Local\CodeBuddyExtension\Data\29778d92-91e1-4369-8953-0334b572f040\VSCode\29778d92-91e1-4369-8953-0334b572f040\history\6cfb7f1180b01726ebbfa63c1a1ebb5b\a3bd5688444547ec8c319bce5b6438f5\assets\image.27ce746626.png")
OUT = ROOT / "store-assets/screenshots/en/screenshot-1-browser.png"

with Image.open(SOURCE) as opened:
    im = opened.convert("RGB")
W, H = im.size
assert (W, H) == (1080, 643), "coordinates below were calibrated for 1080x643: %s" % ((W, H),)
d = ImageDraw.Draw(im)

frame = im.getpixel((400, 20))       # #621E3E
toolbar = im.getpixel((700, 80))     # #C6C954 — clean bookmark-bar spot
page = im.getpixel((100, 300))       # #E9F1C8

# 1) second tab ("Ask Gemini") — keep only the New Tab tab and the real caption panel
d.rectangle((840, 0, 972, 30), fill=frame)
d.line((840, 31, 972, 31), fill=im.getpixel((400, 31)))  # preserve the 1px edge
# 2) toolbar extension icons; keep the three-dot menu at the far right
d.rectangle((810, 36, 1055, 64), fill=toolbar)
# 3) personal bookmark names/icons, keeping the apps-grid button at the far left
d.rectangle((32, 66, 620, 95), fill=toolbar)
# 4) New Tab profile avatar: copy each row from a clean neighbour
for y in range(108, 138):
    clean = im.getpixel((1030, y))
    d.line((1038, y, 1064, y), fill=clean)

# Adapt the whole browser to 1280x800 with a slight stretch, no bars or cropping.
im = im.resize((1280, 800), Image.Resampling.LANCZOS)
OUT.parent.mkdir(parents=True, exist_ok=True)
for attempt in range(5):
    try:
        im.save(OUT)
        break
    except OSError:                   # PIL intermittently fails on this non-ASCII path
        time.sleep(0.35 * (attempt + 1))
else:
    raise OSError("could not save screenshot-1-browser.png")
assert Image.open(OUT).size == (1280, 800)
print("saved:", OUT.relative_to(ROOT), im.size)
