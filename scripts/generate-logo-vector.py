#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Garden Berry Theme — flat vector logo candidates (SVG, headless Chromium).

Style: flat, solid fills only, no gradients, no highlights, no outlines.
Six marks around a botanical-garden idea: berries, bamboo, cypress and a
chrysanthemum, using the five palette tones plus a deeper berry ink.

Playwright screenshots each SVG cell with omit_background=True (true
transparency); PIL composes the contact sheets, inline strip and the official
logo/logo.png exported from SELECTED.
"""
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
os.chdir(str(ROOT))                      # relative paths only (non-ASCII path safety)

SIZE = 128
CELL = 512
PREVIEW = 256
SELECTED = "01"
CAND_DIR = Path("logo/candidates")
LOGO_OUT = Path("logo/logo.png")

YLANG = "#FFEC8E"
BAMBOO = "#C6C954"
CYPRESS = "#667436"
CHRYS = "#D9828D"
BERRY = "#621E3E"
INK = "#4A1930"


def svg_open(body, defs=""):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
            'viewBox="0 0 256 256">%s<g transform="translate(128 128) scale(0.94) '
            'translate(-128 -128)">%s</g></svg>' % (CELL, CELL, defs, body))


def circle(cx, cy, r, fill):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx, cy, r, fill)


def rrect(x, y, w, h, r, fill):
    return ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>'
            % (x, y, w, h, r, fill))


def petal(cx, cy, length, width, angle, fill):
    return ('<g transform="translate(%.1f %.1f) rotate(%.1f)">'
            '<ellipse cx="0" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/></g>'
            % (cx, cy, angle, -length * 0.5, width * 0.5, length * 0.5, fill))


def leaf(cx, cy, length, width, angle, fill):
    return petal(cx, cy, length, width, angle, fill)


# ------------------------------------------------------------------ candidates
SVG_01 = svg_open("""
%s
%s
%s
%s
""" % (circle(128, 128, 96, CHRYS),
       '<path d="M128 206 C128 160 126 126 132 94" fill="none" stroke="%s" '
       'stroke-width="7" stroke-linecap="round"/>' % CYPRESS,
       leaf(100, 166, 52, 22, -38, CYPRESS),
       circle(132, 92, 30, BERRY)))

SVG_02 = svg_open("""
%s
%s
%s
""" % (circle(128, 128, 96, CYPRESS),
       ''.join(petal(128, 128, 96, 30, a, CHRYS) for a in range(0, 360, 60)),
       circle(128, 128, 24, YLANG)))

SVG_03 = svg_open("""
%s
%s
%s
%s
""" % (circle(128, 128, 96, CHRYS),
       rrect(124, 62, 8, 132, 4, CYPRESS),
       leaf(104, 112, 48, 18, -36, BERRY),
       leaf(152, 158, 48, 18, 36, CYPRESS)))

SVG_04 = svg_open("""
%s
%s
%s
""" % (circle(128, 128, 96, BERRY),
       '<path d="M60 214 V130 a68 68 0 0 1 136 0 V214 Z" fill="%s"/>' % YLANG,
       circle(128, 126, 24, CHRYS)))

SVG_05 = svg_open("""
%s
%s
%s
%s
""" % (circle(128, 128, 96, CHRYS),
       circle(100, 110, 34, BERRY),
       circle(158, 132, 28, INK),
       circle(116, 174, 24, YLANG)))

SVG_06 = svg_open("""
%s
%s
%s
""" % (circle(128, 128, 96, BAMBOO),
       ''.join(petal(128, 128, 92, 28, a, CHRYS) for a in range(0, 360, 45)),
       circle(128, 128, 22, CYPRESS)))

CANDIDATES = [
    ("01", "berry-sprig", "A wild berry on a chrysanthemum disc", SVG_01),
    ("02", "chrysanthemum", "Six-petal chrysanthemum on cypress", SVG_02),
    ("03", "bamboo-sprig", "A bamboo stem with two leaves", SVG_03),
    ("04", "garden-arch", "A pale garden arch with a rose centre", SVG_04),
    ("05", "berry-trio", "Three berries on a rose disc", SVG_05),
    ("06", "flower-eight", "Eight-petal flower on bamboo", SVG_06),
]


def font(size, bold=False):
    for name in (("segoeuib.ttf", "seguisb.ttf") if bold else ("segoeui.ttf", "segoeuisl.ttf")):
        p = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_cells():
    cells = "".join('<div id="cell%s" style="width:%dpx;height:%dpx">%s</div>'
                    % (num, CELL, CELL, svg) for num, _n, _d, svg in CANDIDATES)
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>'
            'html,body{margin:0;padding:0;background:transparent}'
            '#grid{display:flex;flex-wrap:wrap;width:%dpx}div[id^=cell]{display:block}'
            '</style></head><body><div id="grid">%s</div></body></html>' % (CELL * 3, cells))
    out = {}
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": CELL * 3, "height": CELL * 2})
        pg.set_content(html)
        for num, name, _d, _svg in CANDIDATES:
            path = CAND_DIR / ("%s-%s.png" % (num, name))
            pg.locator("#cell" + num).screenshot(path=str(path), omit_background=True)
            img = Image.open(path).convert("RGBA").resize((PREVIEW, PREVIEW), Image.LANCZOS)
            img.save(path)
            bbox = img.split()[3].getbbox()
            assert bbox, "candidate %s rendered empty" % name
            assert bbox[0] > 6 and bbox[1] > 6 and bbox[2] < PREVIEW - 6 and bbox[3] < PREVIEW - 6, \
                "candidate %s touches the canvas edge: %s" % (name, bbox)
            out[num] = img
            print("candidate %s %s -> alpha bbox %s" % (num, name, bbox))
        b.close()
    return out


def contact_sheet(rendered, bg, txt, sub, path, title):
    cols, rows = 3, 2
    cw, ch = 384, 374
    gap, margin = 28, 40
    W = margin * 2 + cols * cw + (cols - 1) * gap
    H = margin * 2 + 34 + rows * ch + (rows - 1) * gap
    sheet = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(sheet)
    f_title, f_name, f_desc, f_file = font(24, True), font(21, True), font(15), font(14)
    d.text((margin, margin), title, font=f_title, fill=txt)
    y0 = margin + 34
    for i, (num, name, desc, _svg) in enumerate(CANDIDATES):
        r, c = divmod(i, cols)
        x = margin + c * (cw + gap)
        y = y0 + r * (ch + gap)
        big = rendered[num].resize((220, 220), Image.LANCZOS)
        sheet.paste(big, (x + (cw - 220) // 2, y + 14), big)
        d.text((x + 18, y + 250), "%s · %s" % (num, name), font=f_name, fill=txt)
        d.text((x + 18, y + 280), desc, font=f_desc, fill=sub)
        thumb = rendered[num].resize((32, 32), Image.LANCZOS)
        sheet.paste(thumb, (x + 18, y + 330), thumb)
        d.text((x + 60, y + 339), "%s.png  256x256" % name, font=f_file, fill=sub)
    sheet.save(path)
    print("saved:", path, sheet.size)


def inline_strip(rendered, path):
    n, cell, gap, margin = len(CANDIDATES), 108, 22, 30
    W = margin * 2 + n * cell + (n - 1) * gap
    H = margin * 2 + cell + 30
    strip = Image.new("RGB", (W, H), YLANG)
    d = ImageDraw.Draw(strip)
    f = font(15, True)
    for i, (num, _n, _d, _s) in enumerate(CANDIDATES):
        x = margin + i * (cell + gap)
        img = rendered[num].resize((cell, cell), Image.LANCZOS)
        strip.paste(img, (x, margin), img)
        d.text((x + cell // 2 - 8, margin + cell + 8), num, font=f, fill=BERRY)
    strip.save(path)
    print("saved:", path, strip.size)


def main():
    CAND_DIR.mkdir(parents=True, exist_ok=True)
    rendered = render_cells()
    contact_sheet(rendered, YLANG, BERRY, CYPRESS,
                  CAND_DIR / "contact-light.png", "Garden Berry — flat candidates (ylang page)")
    contact_sheet(rendered, BERRY, YLANG, CHRYS,
                  CAND_DIR / "contact-dark.png", "Garden Berry — candidates on the frame")
    inline_strip(rendered, CAND_DIR / "inline-strip.png")
    sel = [c for c in CANDIDATES if c[0] == SELECTED][0]
    icon = rendered[sel[0]].resize((SIZE, SIZE), Image.LANCZOS)
    icon.save(LOGO_OUT)
    print("official icon from SELECTED=%s (%s):" % (sel[0], sel[1]), LOGO_OUT, icon.size)


if __name__ == "__main__":
    main()
