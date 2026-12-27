#!/usr/bin/env python3
"""Regenerate the review figures in charcoal-and-gold style.

Chart numbers come from data/revisions.csv and data/sessions.csv.
Contact-sheet screenshots come from figures/src/, which holds the selected
tool captures extracted from the published sheets.
"""
from __future__ import annotations

import csv
import os
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
SRC = FIGURES / "src"
CIRCUIT = Path(__file__).resolve().parent / "circuit"
WORK = Path("/tmp/figure-render")
MAX_BYTES = 1_000_000

FONT_DIR = Path("/usr/share/fonts/truetype/macos")
CHROME = "/usr/bin/google-chrome-stable"
CHROME_PROFILE = "/tmp/figure-chrome-profile"

# Style tokens from the Maya-L charcoal-and-gold graphic.
BG = "#13110d"
CARD = "rgba(22,19,14,0.92)"
GOLD = "#e5b33d"
GOLD_SOFT = "#f0c869"
SLATE = "#9cbede"
SLATE_DEEP = "#7fa8d4"
INK = "#f4f1ea"
BODY = "#ece8df"
MUTED = "#d8d4ca"
FOOT = "#a9a497"
DIM = "#9c978b"


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def circuit_svg(width: int, height: int, scale: float = 0.50) -> str:
    tl = (CIRCUIT / "tl.path").read_text().strip()
    tr = (CIRCUIT / "tr.path").read_text().strip()
    bl = (CIRCUIT / "bl.path").read_text().strip()
    br = (CIRCUIT / "br.path").read_text().strip()
    art_w, art_h = 1448, 1086
    return f'''<svg class="bg" xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="{width}" height="{height}" fill="{BG}"/>
<g transform="translate(0,0) scale({scale})"><path d="{tl}" fill="{GOLD}" fill-rule="evenodd"/></g>
<g transform="translate({width},0) scale({scale}) translate(-{art_w},0)"><path d="{tr}" fill="{GOLD}" fill-rule="evenodd"/></g>
<g transform="translate(0,{height}) scale({scale}) translate(0,-{art_h})"><path d="{bl}" fill="{GOLD}" fill-rule="evenodd"/></g>
<g transform="translate({width},{height}) scale({scale}) translate(-{art_w},-{art_h})"><path d="{br}" fill="{GOLD}" fill-rule="evenodd"/></g>
</svg>'''


def base_css(width: int, height: int) -> str:
    return f'''
@font-face{{font-family:Inter;src:url("file://{FONT_DIR}/Inter-Regular.ttf");font-weight:400}}
@font-face{{font-family:Inter;src:url("file://{FONT_DIR}/Inter-Medium.ttf");font-weight:500}}
@font-face{{font-family:Inter;src:url("file://{FONT_DIR}/Inter-SemiBold.ttf");font-weight:600}}
@font-face{{font-family:Inter;src:url("file://{FONT_DIR}/Inter-Bold.ttf");font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{overflow:hidden;background:{BG};font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
body{{width:{width}px;height:{height}px;position:relative;color:{INK}}}
.bg{{position:absolute;left:0;top:0;z-index:0}}
.wrap{{position:absolute;inset:0;z-index:1;padding:64px 72px 88px;display:flex;flex-direction:column}}
h1{{color:{INK};font-size:40px;font-weight:700;letter-spacing:-0.02em;line-height:1.2}}
.sub{{color:{MUTED};font-size:20px;font-weight:500;margin-top:12px;line-height:1.35}}
.pill{{display:inline-block;border:1.5px solid rgba(229,179,61,0.55);border-radius:999px;padding:4px 16px;color:{GOLD_SOFT};font-size:16px;font-weight:650;background:rgba(229,179,61,0.08);letter-spacing:0.01em}}
.foot{{margin-top:auto;padding:18px 28px 0;color:{FOOT};font-size:16px;font-weight:450;line-height:1.4}}
'''


def page(width: int, height: int, css: str, body: str) -> str:
    return (
        "<!doctype html><html><head><meta charset='utf-8'><style>"
        + base_css(width, height)
        + css
        + "</style></head><body>"
        + circuit_svg(width, height)
        + body
        + "</body></html>"
    )


def file_url(path: Path) -> str:
    return path.resolve().as_uri()


def render(html: str, png: Path, width: int, height: int, scale: int = 2) -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    hp = WORK / (png.stem + ".html")
    hp.write_text(html, encoding="utf-8")
    Path(CHROME_PROFILE).mkdir(parents=True, exist_ok=True)
    if png.exists():
        png.unlink()
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={CHROME_PROFILE}",
            f"--force-device-scale-factor={scale}",
            f"--window-size={width},{height}",
            f"--screenshot={png}",
            hp.as_uri(),
        ],
        check=True,
        capture_output=True,
        timeout=60,
    )
    if not png.exists():
        raise SystemExit(f"Chrome did not write {png}")


def save_jpeg(png: Path, dest: Path, max_bytes: int = MAX_BYTES) -> None:
    im = Image.open(png).convert("RGB")
    quality = 90
    while quality >= 70:
        im.save(dest, format="JPEG", quality=quality, optimize=True, progressive=True, subsampling=1)
        if dest.stat().st_size <= max_bytes:
            return
        quality -= 4
    raise SystemExit(f"{dest} is still {dest.stat().st_size} bytes after compression")


def save_png(png: Path, dest: Path) -> None:
    im = Image.open(png).convert("RGB")
    im.save(dest, format="PNG", optimize=True)
    if dest.stat().st_size > MAX_BYTES:
        raise SystemExit(f"{dest} is {dest.stat().st_size} bytes")


def chart_rows() -> list[dict]:
    sessions = {r["key"]: r for r in read_csv("sessions.csv")}
    rows = []
    for rec in read_csv("revisions.csv"):
        key = rec["key"]
        first = int(rec["first_calls"])
        later = int(rec["later_calls"])
        sess = sessions[key]
        rows.append(
            {
                "key": key,
                "name": sess["project"],
                "local": sess["cohort"] == "local",
                "first": first,
                "later": later,
                "total": first + later,
            }
        )
    rows.sort(key=lambda r: (-r["total"], r["key"]))
    first_sum = sum(r["first"] for r in rows)
    later_sum = sum(r["later"] for r in rows)
    if first_sum != 1862 or later_sum != 680 or first_sum + later_sum != 2542:
        raise SystemExit(f"unexpected call totals: {first_sum} + {later_sum}")
    return rows


def build_chart() -> None:
    rows = chart_rows()
    width, height = 1600, 1220
    max_total = max(r["total"] for r in rows)
    axis_max = 360
    if max_total > axis_max:
        raise SystemExit("axis max too small")
    ticks = [0, 90, 180, 270, 360]
    bars = []
    for i, row in enumerate(rows):
        first_pct = 100.0 * row["first"] / axis_max
        later_pct = 100.0 * row["later"] / axis_max
        star = " *" if row["local"] else ""
        alt = " alt" if i % 2 == 0 else ""
        bars.append(
            f'''<div class="row{alt}">
              <div class="name">{row["name"]}{star}</div>
              <div class="track">
                <div class="bar first" style="width:{first_pct:.4f}%"></div>
                <div class="bar later" style="width:{later_pct:.4f}%"></div>
              </div>
              <div class="vals">{row["first"]} + {row["later"]}</div>
            </div>'''
        )
    tick_html = "".join(
        f'<span style="left:{100.0 * t / axis_max:.4f}%">{t}</span>' for t in ticks
    )
    css = f'''
.wrap{{padding:68px 76px 92px}}
h1{{font-size:42px}}
.legend{{display:flex;gap:28px;align-items:center;margin-top:22px}}
.swatch{{display:inline-block;width:18px;height:18px;border-radius:4px;margin-right:8px;vertical-align:-3px}}
.swatch.first{{background:{GOLD}}}
.swatch.later{{background:{SLATE_DEEP}}}
.legend span{{color:{BODY};font-size:20px;font-weight:600}}
.axis{{display:grid;grid-template-columns:340px 1fr 150px;margin-top:22px;align-items:end}}
.axis .ticks{{position:relative;height:28px;margin:0 8px}}
.axis .ticks span{{position:absolute;transform:translateX(-50%);color:{DIM};font-size:16px;font-weight:600;font-variant-numeric:tabular-nums}}
.axis .head{{color:{GOLD_SOFT};font-size:16px;font-weight:650;text-align:right;letter-spacing:0.04em}}
.panel{{margin-top:6px;background:{CARD};border:1.5px solid rgba(229,179,61,0.25);border-radius:20px;padding:10px 18px 12px}}
.row{{display:grid;grid-template-columns:340px 1fr 150px;align-items:center;height:58px;padding:0 8px}}
.row.alt{{background:rgba(255,255,255,0.028);border-radius:10px}}
.name{{color:{BODY};font-size:22px;font-weight:600;padding-right:16px;white-space:nowrap}}
.track{{display:flex;height:22px;margin:0 8px;background:rgba(255,255,255,0.03);border-radius:6px;overflow:hidden;position:relative}}
.track:before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(to right, transparent 0, transparent calc(25% - 1px), rgba(229,179,61,0.12) calc(25% - 1px), rgba(229,179,61,0.12) 25%)}}
.bar{{height:100%;position:relative;z-index:1}}
.bar.first{{background:{GOLD}}}
.bar.later{{background:{SLATE_DEEP}}}
.vals{{color:{GOLD_SOFT};font-size:22px;font-weight:650;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
'''
    body = f'''<div class="wrap">
<h1>How many tool calls did each build need?</h1>
<div class="sub">Hy4.1 flash · I counted each check, change and retry in the turn when the model requested it.</div>
<div class="legend">
  <span><i class="swatch first"></i>First turn</span>
  <span><i class="swatch later"></i>Later turns</span>
  <span class="pill">12 reviewed builds · 2,542 calls</span>
</div>
<div class="axis"><div></div><div class="ticks">{tick_html}</div><div class="head">First + later</div></div>
<div class="panel">{''.join(bars)}</div>
<div class="foot">* Local Maya-L. Later turns include corrections, changes in scope and recovery after interruptions. Numbers from revisions.csv.</div>
</div>'''
    png = WORK / "turn-calls.png"
    render(page(width, height, css, body), png, width, height, scale=2)
    save_png(png, FIGURES / "turn-calls.png")


def sheet_css(cols: int, img_h: int) -> str:
    return f'''
.grid{{display:grid;grid-template-columns:repeat({cols},1fr);gap:18px 20px;margin-top:22px}}
.card{{background:{CARD};border:1.5px solid rgba(229,179,61,0.25);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}}
.shot{{height:{img_h}px;background:#0d0c0a;display:flex;align-items:center;justify-content:center}}
.shot img{{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;display:block}}
.meta{{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 14px 12px}}
.label{{color:{INK};font-size:18px;font-weight:650;line-height:1.25}}
.code{{color:{GOLD_SOFT};font-size:16px;font-weight:650;font-variant-numeric:tabular-nums;white-space:nowrap}}
'''


def card(src: Path, label: str, code: str) -> str:
    return (
        f'<div class="card"><div class="shot"><img src="{file_url(src)}" alt=""></div>'
        f'<div class="meta"><div class="label">{label}</div><div class="code">{code}</div></div></div>'
    )


def build_scenes() -> None:
    sessions = {r["key"]: r["project"] for r in read_csv("sessions.csv")}
    figures = [r for r in read_csv("figures.csv") if r["figure"] == "scenes"]
    width, height = 1620, 1900
    cards = []
    for rec in figures:
        key = rec["key"]
        seq = rec["result_seq"]
        src = SRC / f"scene-{key}-{seq}.jpg"
        if not src.exists():
            raise SystemExit(f"missing {src}")
        cards.append(card(src, sessions[key], f"{key} · {seq}"))
    css = sheet_css(3, 292)
    body = f'''<div class="wrap">
<h1>Hy4.1 flash · Twelve browser scenes</h1>
<div class="sub">11 hosted builds + Golden Hour Village on local Maya-L · Selected tool captures</div>
<div class="grid">{''.join(cards)}</div>
<div class="foot">Each code and number identifies the source event in figures.csv. These are working views, not a scorecard.</div>
</div>'''
    png = WORK / "scenes.png"
    render(page(width, height, css, body), png, width, height, scale=2)
    save_jpeg(png, FIGURES / "scenes.jpg")


def build_water() -> None:
    width, height = 1680, 1440
    items = [
        ("water-P06-752.jpg", "Clapwater / First turn", "P06 · 752"),
        ("water-P06-854.jpg", "Clapwater / After the side-wall edit", "P06 · 854"),
        ("water-P09-1827.jpg", "Glacier / During the second turn", "P09 · 1827"),
        ("water-P09-2004.jpg", "Glacier / After the shoreline edit", "P09 · 2004"),
    ]
    cards = [card(SRC / name, label, code) for name, label, code in items]
    css = sheet_css(2, 500)
    css += ".label{font-size:20px}.code{font-size:17px}"
    body = f'''<div class="wrap">
<h1>Water at the edge · Two different problems</h1>
<div class="sub">Hy4.1 flash · Clapwater Bastion and Beach under the Glacier · Selected tool captures</div>
<div class="grid">{''.join(cards)}</div>
<div class="foot">Top: look along the right edge of the base. Bottom: look at the dark bands below the ice. Actual tool captures; the waves are at different points in their cycle.</div>
</div>'''
    png = WORK / "water-edges.png"
    render(page(width, height, css, body), png, width, height, scale=2)
    save_jpeg(png, FIGURES / "water-edges.jpg")


def build_village() -> None:
    width, height = 1560, 1900
    items = [
        ("village-P12-220.jpg", "Early river and village", "P12 · 220"),
        ("village-P12-453.jpg", "Early dusk lighting", "P12 · 453"),
        ("village-P12-1111.jpg", "Revised river route", "P12 · 1111"),
        ("village-P12-1315.jpg", "Market from above", "P12 · 1315"),
        ("village-P12-1370.jpg", "Bridge and water", "P12 · 1370"),
        ("village-P12-1380.jpg", "Market at street level", "P12 · 1380"),
    ]
    cards = [card(SRC / name, label, code) for name, label, code in items]
    css = sheet_css(2, 430)
    css += ".label{font-size:20px}.code{font-size:17px}"
    body = f'''<div class="wrap">
<h1>Golden Hour Village · Local Maya-L</h1>
<div class="sub">Hy4.1 flash · Read left to right, then down · Camera angles differ between captures</div>
<div class="grid">{''.join(cards)}</div>
<div class="foot">The first two views are from the initial turn. The others show the revised river, plaza and bridge.</div>
</div>'''
    png = WORK / "village.png"
    render(page(width, height, css, body), png, width, height, scale=2)
    save_jpeg(png, FIGURES / "village.jpg")


def build_cover(src_name: str, dest_name: str, width: int, height: int, img_h: int) -> None:
    src = SRC / src_name
    css = f'''
.wrap{{padding:52px 64px 84px}}
h1{{font-size:34px}}
.frame{{margin-top:18px;background:{CARD};border:1.5px solid rgba(229,179,61,0.35);border-radius:18px;overflow:hidden;padding:10px}}
.frame img{{width:100%;height:{img_h}px;object-fit:contain;object-position:center;display:block;border-radius:10px;background:#0d0c0a}}
'''
    body = f'''<div class="wrap">
<div style="display:flex;justify-content:space-between;align-items:center;gap:16px">
  <h1>Golden Hour Village · Local Maya-L</h1>
  <span class="pill">P12 · 1111</span>
</div>
<div class="sub">Hy4.1 flash · Revised river route · selected tool capture</div>
<div class="frame"><img src="{file_url(src)}" alt=""></div>
<div class="foot">Same P12 capture at event 1111. The scene is framed, not regenerated.</div>
</div>'''
    png = WORK / (Path(dest_name).stem + ".png")
    render(page(width, height, css, body), png, width, height, scale=2)
    save_jpeg(png, FIGURES / dest_name)


def main() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    build_chart()
    build_scenes()
    build_water()
    build_village()
    build_cover("cover-wide.jpg", "cover.jpg", 1480, 820, 512)
    build_cover("cover-16x9.jpg", "cover-16x9.jpg", 1480, 1020, 720)
    for name in [
        "turn-calls.png",
        "scenes.jpg",
        "water-edges.jpg",
        "village.jpg",
        "cover.jpg",
        "cover-16x9.jpg",
    ]:
        path = FIGURES / name
        im = Image.open(path)
        print(f"{name}: {im.size[0]}x{im.size[1]} {path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
