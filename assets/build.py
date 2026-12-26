"""Draws the SVGs in this folder. Text becomes outlines, so it looks the same everywhere.

pip install uharfbuzz
python build.py path/to/Antonio.ttf path/to/Geist.ttf
(both are variable fonts from github.com/google/fonts)
"""
import math
import random
import sys
from pathlib import Path

import uharfbuzz as hb

OUT = Path(__file__).parent
FACES = {n: hb.Face(hb.Blob.from_file_path(p)) for n, p in zip(("display", "sans"), sys.argv[1:3])}

HOT, INK, PAPER, MUTED = "#FF5B14", "#0F0F0F", "#F6F5F1", "#9C988F"


def text(s, x, y, size, fill=INK, face="sans", wght=400, anchor="start", track=0, fit=None):
    """Return a <path> for s with its baseline at y. fit scales the text to a width."""
    font = hb.Font(FACES[face])
    font.set_variations({"wght": wght})
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    upem = FACES[face].upem
    adv = sum(p.x_advance for p in buf.glyph_positions) / upem
    if fit:
        size = fit / adv
    k = size / upem
    width = adv * size + track * (len(buf.glyph_infos) - 1)
    cx = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
    d = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        ox, oy = cx + pos.x_offset * k, y - pos.y_offset * k

        def pt(*a):
            return " ".join(f"{ox + a[i] * k:.1f} {oy - a[i + 1] * k:.1f}" for i in range(0, len(a), 2))

        pen = hb.DrawFuncs()
        pen.set_move_to_func(lambda a, b, _: d.append("M" + pt(a, b)))
        pen.set_line_to_func(lambda a, b, _: d.append("L" + pt(a, b)))
        pen.set_quadratic_to_func(lambda a, b, c, e, _: d.append("Q" + pt(a, b, c, e)))
        pen.set_cubic_to_func(lambda a, b, c, e, f, g, _: d.append("C" + pt(a, b, c, e, f, g)))
        pen.set_close_path_func(lambda _: d.append("Z"))
        font.draw_glyph(info.codepoint, pen)
        cx += pos.x_advance * k + track
    return f'<path fill="{fill}" d="{"".join(d)}"/>'


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" {extra}/>'


def save(name, w, h, body, title):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{title}"><title>{title}</title>{"".join(body)}</svg>\n'
    )


def card(name, w, h, bg, body, title):
    clip = f'<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath>'
    save(name, w, h, [clip, '<g clip-path="url(#c)">', rect(0, 0, w, h, bg), *body, "</g>",
                      rect(1, 1, w - 2, h - 2, "none", 13, 'stroke="#808080" stroke-opacity=".35" stroke-width="2"')], title)


def film(name, w, h, body, title, windows=()):
    """An orange strip of film. The holes are really cut out, so the page shows through."""
    pitch = 40
    holes = [
        rect(x, y, 20, 14, "#000", 4)
        for y in (16, h - 30)
        for x in range(-pitch * 9 + 10, w, pitch)
    ]
    style = (
        "<style>@keyframes wind{from{transform:translateX(0)}to{transform:translateX(320px)}}"
        ".h{transform:translateX(320px);animation:wind 2.4s cubic-bezier(.16,1,.3,1) both}"
        "@media (prefers-reduced-motion:reduce){.h{animation:none}}</style>"
    )
    mask = f'<mask id="m"><rect width="{w}" height="{h}" rx="14" fill="#fff"/><g class="h">{"".join(holes)}</g></mask>'
    save(name, w, h, [style, mask, f'<g mask="url(#m)">{rect(0, 0, w, h, HOT)}</g>', *body], title)


# Header
film("header.svg", 1280, 400, [
    text("ADITYA CHANDA", 48, 268, 0, INK, "display", 700, fit=1184),
    text("I build tools, apps and models.", 50, 336, 32, INK, wght=500),
    text("Sugar Land, Texas", 1230, 336, 32, INK, wght=500, anchor="end"),
], "Aditya Chanda. I build tools, apps and models. Sugar Land, Texas.")

# Merged: one frame of film per project
frames, names = [], [("fasthttp", "Go"), ("grpc-gateway", "Go"), ("snapcraft", "Python"), ("skylos", "Python")]
x = 48
for (n, lang), fw in zip(names, (260, 336, 290, 250)):
    frames += [rect(x, 48, fw, 164, INK, 8),
               text(n, x + 24, 138, 56, PAPER, "display", 600),
               text(lang, x + 24, 184, 26, MUTED)]
    x += fw + 16
film("merged.svg", 1280, 260, frames, "Merged into fasthttp, grpc-gateway, snapcraft and skylos")

# whynot: many differences, one that matters
rnd = random.Random(4)
b = [text("whynot", 56, 214, 190, PAPER, "display", 700),
     text("Terminal", 60, 300, 32, MUTED), text("passes", 200, 300, 32, PAPER, wght=500),
     text("cron", 60, 346, 32, MUTED), text("fails", 200, 346, 32, HOT, wght=500)]
for i in range(13):
    y = 31 + i * 27
    left, right = rnd.randint(90, 230), rnd.randint(90, 230)
    if i == 7:
        b += [rect(690, y - 8, 454, 30, HOT, 5), text("PATH", 917, y + 16, 25, INK, wght=600, anchor="middle")]
    else:
        b += [rect(690, y, left, 14, "#34322F", 3), rect(1144 - right, y, right, 14, "#34322F", 3)]
card("whynot.svg", 1200, 400, INK, b, "whynot: of all the differences between your terminal and cron, PATH is the one that breaks the command")

# MindBridge: a year in pixels on a notebook page
MOODS = ["#B7A6EA", "#8FC9F2", "#F8DD72", "#FBA95E", "#F590B6"]
b = [rect(0, y, 1200, 2, "#DCE5F3") for y in range(52, 400, 42)]
b += [rect(36, 0, 2, 400, "#F3B9C8"), text("MindBridge", 64, 206, 130, "#1F3FB8", "display", 700),
      text("A mood tracker for teenagers", 68, 288, 32, "#2A2F45", wght=500)]
rnd, m = random.Random(22), 2.4
for month, days in enumerate((31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)):
    for day in range(days):
        m = min(4.4, max(0, m + rnd.gauss(0.03, 0.75)))
        if rnd.random() > 0.1:
            b.append(rect(680 + day * 15.2, 62 + month * 23.4, 12.6, 19, MOODS[round(m)], 3))
card("mindbridge.svg", 1200, 400, "#FBFCFE", b, "MindBridge: a sample year of moods, one colored square per day")

# agent-undo-test: the real results, one row per disaster, one column per tool
RESULTS = """YYYYYYYYYYPPN YYYYYYYYYYYYN YYYYYYYYYYYYP YYYYYYYYYYYYP YYYYYYNNNNYNN YYYNNNNNNNPPN
YNNNNNNNNNNNN YYYPPPPPPNPPN YNNNNNNNNNNNN YYYNNNYYYNNNN YYYYYYYYYYYYP NYNYYYYYNYYYN
YNNNNNNNNNNNN NNNNNNNNNNNNN NNNNNNNNNNNNN NNNNNNNNNNNNN""".split()
b = [text("agent-undo-test", 32, 98, 74, INK, "display", 700)]
for r, row in enumerate(RESULTS):
    for c, v in enumerate(row):
        x, y = 32 + c * 41.4, 134 + r * 13.8
        b.append(rect(x, y, 38, 10.6, {"Y": INK, "P": "#A9A498", "N": "#DEDBD2"}[v], 2))
card("agent-undo-test.svg", 600, 380, "#F1EFE8", b, "agent-undo-test: results grid of 16 disasters against 13 setups. Darker means more files came back")

# ClearSpeech: noise on the left, speech on the right
b, rnd = [text("ClearSpeech", 32, 98, 74, "#EAF6F2", "display", 700)], random.Random(9)
for i in range(67):
    t = i / 66
    voice = abs(math.sin(i * 0.33)) ** 1.5 * (0.45 + 0.55 * abs(math.sin(i * 0.09 + 1))) * 92
    clean = 1 / (1 + math.exp(-(t - 0.5) * 22))
    a = max(2.5, voice + (1 - clean) * rnd.uniform(14, 88) * (1 - voice / 150))
    b.append(rect(32 + i * 8.06, 244 - a, 4.6, 2 * a, "#5BE0B3" if clean > 0.5 else "#3F6F68", 2.3))
card("clearspeech.svg", 600, 380, "#0C2B2A", b, "ClearSpeech: a noisy waveform turning into clean speech")

# Ringlet: a timer ring
R, cx, cy = 96, 452, 224
circ = 2 * math.pi * R
b = [text("Ringlet", 32, 98, 74, "#2B1B4D", "display", 700),
     text("Focus", 34, 316, 30, "#5A4A80", wght=500), text("macOS and Windows", 34, 352, 24, "#5A4A80"),
     f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#C9BBEE" stroke-width="18"/>',
     f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#5B2FD6" stroke-width="18" stroke-linecap="round" '
     f'stroke-dasharray="{circ * .68:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>',
     text("17:00", cx, cy + 17, 50, "#2B1B4D", wght=600, anchor="middle")]
card("ringlet.svg", 600, 380, "#E4DAFA", b, "Ringlet: a focus timer with 17 minutes left")

# numpy-mnist: a digit on the 28 by 28 grid the network reads
b = [text("numpy-mnist", 32, 98, 74, PAPER, "display", 700),
     text("98%", 32, 310, 112, PAPER, "display", 600), text("test accuracy", 34, 350, 24, MUTED)]
stroke = [(14 + 5.2 * math.sin(a), 8.8 - 4.6 * math.cos(a)) for a in [i * math.pi / 40 for i in range(80)]]
stroke += [(14 + 6.2 * math.sin(a), 18.9 - 5.3 * math.cos(a)) for a in [i * math.pi / 40 for i in range(80)]]
for gy in range(28):
    for gx in range(28):
        d = min(math.hypot(gx + .5 - px, gy + .5 - py) for px, py in stroke)
        v = max(0, min(1, 1.9 - d))
        g = round(34 + v * 212)
        b.append(rect(324 + gx * 8.7, 116 + gy * 8.7, 7.7, 7.7, f"rgb({g},{g},{max(0, g - 5)})", 1))
card("numpy-mnist.svg", 600, 380, INK, b, "numpy-mnist: a handwritten 8 on a 28 by 28 grid. 98% test accuracy")
