#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Store screenshot #2 + promo tiles for Garden Berry.

The real-browser screenshot is preserved as-is; only the introduction and promo
tiles are rendered here. Background #EAF0F4 is a cool pale grey outside the
botanical palette and clearly distinct from every swatch.
"""
import base64
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "store-assets"
BG = "#EAF0F4"          # deliberately outside the palette tones
BERRY = "#621E3E"
PAGE = "#E9F1C8"


def embedded(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()


logo = embedded(ROOT / "logo/logo.png")
native = embedded(OUT / "screenshots/en/screenshot-1-browser.png")

css = """
*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;color:#621E3E}
h1{font-family:Georgia,serif;font-weight:normal}
.kicker{font-size:11px;letter-spacing:3px}
.intro{width:1280px;height:800px;background:#EAF0F4;padding:50px 66px;position:relative}
.intro>img{position:absolute;right:66px;top:50px;width:96px;height:96px}
.intro h1{font-size:52px;margin:18px 0 10px}
.intro .sub{font-size:21px;margin:0}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px}
.tile{height:160px;border-radius:18px;padding:24px;display:flex;flex-direction:column;justify-content:end}
.tile b{font-size:24px}.tile span{font-size:14px;margin-top:10px}
.foot{font-size:14px;margin-top:22px}
.small{width:440px;height:280px;background:#EAF0F4;display:flex;align-items:center;justify-content:center;text-align:center;padding-bottom:22px}
.small img{width:88px;height:88px;display:block;margin:0 auto 12px}
.small h1{font-size:29px;margin:0 0 14px}.small p{font-size:13px;margin:0 0 20px}
.wide{width:1400px;height:560px;background:#EAF0F4;display:flex;align-items:center;justify-content:center;gap:46px;padding:34px 46px}
.copy{width:390px;flex:none}
.copy img{width:100px;height:100px;display:block;margin-bottom:6px}
.copy h1{font-size:54px;line-height:1.05;margin:12px 0 20px}
.copy p{font-size:19px;line-height:1.5;margin:0 0 24px}
.preview{width:800px;flex:none;line-height:0}
.preview img{width:800px;height:500px;display:block;object-fit:cover}
"""

palette = [
    ("Wild Berry", "#621E3E", "Frame", PAGE),
    ("Bamboo", "#C6C954", "Toolbar", BERRY),
    ("Ylang", "#FFEC8E", "Accent", BERRY),
    ("Cypress", "#667436", "Accent", PAGE),
    ("Chrysanthemum", "#D9828D", "Buttons", BERRY),
    ("Pastel Green", "#E9F1C8", "New Tab page", BERRY),
]
tiles = "".join(
    '<div class="tile" style="background:%s;color:%s"><b>%s</b><span>%s · %s</span></div>'
    % (hexv, ink, name, hexv, role) for name, hexv, role, ink in palette
)
intro = (
    '<div class="intro"><img src="%s"><div class="kicker">A QUIET BOTANICAL MOMENT</div>'
    '<h1>Garden Berry Theme</h1><p class="sub">Wild berry, bamboo green and a pastel garden page.</p>'
    '<div class="grid">%s</div>'
    '<p class="foot">Native Chrome interface · Solid colors · No wallpaper required</p></div>'
) % (logo, tiles)
small = (
    '<div class="small"><div><img src="%s"><h1>Garden Berry</h1>'
    '<p>A vintage botanical browser.</p><div class="kicker">CHROME THEME</div></div></div>'
) % logo
wide = (
    '<div class="wide"><div class="copy"><img src="%s"><h1>Garden<br>Berry</h1>'
    '<p>Wild berry frame.<br>Bamboo toolbar. Pastel page.</p>'
    '<div class="kicker">CHROME THEME</div></div>'
    '<div class="preview"><img src="%s"></div></div>'
) % (logo, native)

jobs = [
    ("screenshot-2-introduction", 1280, 800, intro, "screenshots/en/screenshot-2-introduction.png"),
    ("promo-440x280", 440, 280, small, "promo/440x280.png"),
    ("promo-1400x560", 1400, 560, wide, "promo/1400x560.png"),
]

with sync_playwright() as p:
    engine = p.chromium.launch(headless=True, executable_path=str(
        Path.home() / "AppData/Local/ms-playwright/chromium-1248/chrome-win64/chrome.exe"))
    page = engine.new_page(device_scale_factor=1)
    for name, w, h, body, dest in jobs:
        html = '<html lang="en"><meta charset="utf-8"><style>' + css + "</style><body>" + body + "</body></html>"
        ref = OUT / "references" / (name + ".html")
        ref.parent.mkdir(parents=True, exist_ok=True)
        ref.write_text(html, encoding="utf-8")
        target = OUT / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        page.set_viewport_size({"width": w, "height": h})
        page.set_content(html)
        page.evaluate("document.fonts.ready")
        if name == "screenshot-2-introduction":
            assert page.locator(".intro").evaluate("(el)=>el.scrollHeight<=el.clientHeight")
        page.screenshot(path=str(target))
        assert Image.open(target).size == (w, h)
        print("rendered:", target.relative_to(ROOT))
    engine.close()
