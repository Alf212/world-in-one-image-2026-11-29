#!/usr/bin/env python3
"""Draw the front page that sums up Sunday 29 November 2026's world news.

Stories are the events reported on 29 November 2026 up to the morning
wires (ANI, Reuters schedule, and the day's global news round-ups):
Spain's snap election day leads, with the Eisenkot–Netanyahu unity
talks, Taiwan's local-election results, Iran's Hormuz warning, strikes
on Ukraine, Albania's protests and the Amazon strike in 20 countries.

Drawn with Pillow in Liberation Serif/Sans so every word renders
exactly as written. Layout mirrors the 28 November page: masthead,
lead, six-story grid, markets/health row, black ticker band.

Run:  python3 compose.py   ->   entry.png beside this file
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W = H = 1024
PAPER = (250, 247, 238)
INK = (18, 18, 20)
RULE = (18, 18, 20)
ACCENT = (164, 22, 26)
GREY = (92, 90, 84)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading=1.18):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def kicker(draw, xy, text, color=ACCENT):
    draw.text(xy, text.upper(), font=font(SANS_B, 21), fill=color)
    return xy[1] + 30


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead -------------------------------------------------------------
d.rectangle([0, 0, W, 8], fill=ACCENT)
d.text((512, 26), "THE WORLD IN ONE IMAGE", font=font(SERIF_B, 62),
       fill=INK, anchor="ma")
d.text((512, 102), "Sunday 29 November 2026  ·  The day's world news on one page",
       font=font(SANS, 24), fill=GREY, anchor="ma")
d.line([36, 142, W - 36, 142], fill=RULE, width=4)
d.line([36, 150, W - 36, 150], fill=RULE, width=1)

# ---- lead story -----------------------------------------------------------
y = 168
y = kicker(d, (36, y), "Madrid · Lead story · Election day")
y = text_block(d, (36, y),
               "Spain votes in a snap election that could end the Sánchez era",
               font(SERIF_B, 44), INK, W - 72, leading=1.1)
y += 6
y = text_block(d, (36, y),
               "More than 38.6 million Spaniards are eligible to vote on Sunday: "
               "prime minister Pedro Sánchez fights to keep power against the "
               "conservative People's Party and far-right Vox.",
               font(SERIF, 24), INK, W - 72)
y += 10
d.line([36, y, W - 36, y], fill=RULE, width=2)
y += 16

# ---- six-story grid --------------------------------------------------------
STORIES = [
    ("Jerusalem",
     "Eisenkot invites Netanyahu to unity talks",
     "The centrist leader calls Netanyahu and his team to immediate talks "
     "on a national unity government."),
    ("Taipei, Taiwan",
     "DPP gains in local elections, KMT holds Taipei",
     "The ruling party adds six city and county posts as China sends "
     "warplanes over the strait."),
    ("Tehran · Strait of Hormuz",
     "Iran's army chief: Hormuz stays closed",
     "Tehran says the strait remains shut until its conditions are met; "
     "the US disables another ship breaching its blockade."),
    ("Ukraine war",
     "Russian drones wound three children in Kremenchuk",
     "A strike on Kyiv kills one and hits an administrative building; an "
     "energy site in Bila Tserkva is also struck."),
    ("Tirana, Albania",
     "Protesters clash with police, demand PM resign",
     "Eight are injured and three detained as demonstrators battle police "
     "in the capital."),
    ("Off Yemen",
     "Gunmen seize a cargo ship near Balhaf port",
     "Attackers board and seize a vessel off Yemen's coast, the latest "
     "incident in a year of rising maritime risk."),
]

COL_X = [36, 524]
COL_W = 464
ROW_H = 140
for i, (place, head, body) in enumerate(STORIES):
    cx = COL_X[i % 2]
    cy = y + (i // 2) * ROW_H
    yy = kicker(d, (cx, cy), place)
    yy = text_block(d, (cx, yy), head, font(SERIF_B, 27), INK, COL_W, leading=1.08)
    yy += 3
    text_block(d, (cx, yy), body, font(SERIF, 20), INK, COL_W)

grid_bottom = y + 3 * ROW_H
d.line([36, grid_bottom + 4, W - 36, grid_bottom + 4], fill=RULE, width=2)

# ---- second row: labour + health ------------------------------------------
y2 = grid_bottom + 16
yy = kicker(d, (36, y2), "Labour · 20 countries")
yy = text_block(d, (36, yy),
                "Amazon workers strike in 20 countries over the Black Friday "
                "weekend in the global 'Make Amazon Pay' action.",
                font(SERIF, 21), INK, 600)
yy = kicker(d, (660, y2), "Health · WHO")
text_block(d, (660, yy),
           "WHO urges urgent action on measles immunity gaps across "
           "South-East Asia.",
           font(SERIF, 21), INK, W - 660 - 36)

# ---- ticker ----------------------------------------------------------------
TICK = ("CHINA: FORMER GUANGXI CHIEF SENTENCED TO DEATH WITH REPRIEVE FOR CORRUPTION  ·  "
        "ARGENTINA'S BID TO STOP FALKLANDS OIL DRILLING REJECTED  ·  "
        "GAZA: MSF DEMANDS ANSWERS AFTER ISRAELI STRIKE KILLS TWO STAFF  ·  "
        "MAGNITUDE 6.2 EARTHQUAKE STRIKES KAMCHATKA")
ty = H - 96
d.rectangle([0, ty, W, H], fill=INK)
yy = ty + 12
for line in wrap(d, TICK, font(SANS_B, 17), W - 72):
    d.text((36, yy), line, font=font(SANS_B, 17), fill=(245, 242, 232))
    yy += 24

img.save(OUT, optimize=True)
print("wrote", OUT, img.size)
