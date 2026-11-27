#!/usr/bin/env python3
"""Render the news-image-20261127 entry: a 1024x1024 front-page infographic
summing up world news reported on Friday 27 November 2026.

Sources checked 27 Nov 2026 (all in SOURCES.md): 10things.news daily
briefing (AP, Reuters, BBC, Guardian, Bloomberg, CNN), AP News Summary,
Reuters tariffs takeaways, UNCTAD via Straits Times, CNN Bangkok/Jazan.
Every number below comes from one of those reports; attributions that
were themselves reported as claims are labelled "reportedly" / "blamed".
Text is drawn with PIL fonts only, so nothing is garbled. Deterministic:
same input, same PNG bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024

PAPER = (247, 243, 232)
INK = (18, 28, 52)
NAVY = (13, 32, 66)
GOLD = (198, 158, 32)
RED = (178, 34, 28)
CARD = (255, 255, 255)
LINE = (210, 203, 186)
GREY = (88, 88, 84)
TEAL = (0, 105, 92)
BLUE = (24, 80, 160)
ORANGE = (214, 84, 0)
PURPLE = (110, 38, 150)
GREEN = (42, 120, 48)
SEA = (168, 205, 225)
LAND = (196, 214, 178)

F = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


TITLE = font(F, 56)
SUB = font(FB, 21)
KICK = font(FB, 19)
HEAD = font(FB, 20)
BODY = font(FR, 18)
BODY_B = font(FB, 18)
SMALL = font(FR, 16)
SMALL_B = font(FB, 16)
TAG = font(FB, 15)
FOOT = font(FR, 15)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(s, fnt, max_w):
    while s and d.textlength(s, font=fnt) > max_w:
        s = s[:-1].rstrip()
    return s


def text(x, y, s, fnt, fill=INK):
    d.text((x, y), s, font=fnt, fill=fill)
    return y + fnt.size + 2


def card(x, y, w, h, fill=CARD):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=fill, outline=LINE, width=1)


def tag(x, y, s, color):
    w = d.textlength(s, font=TAG) + 16
    d.rounded_rectangle([x, y, x + w, y + 22], radius=11, fill=color)
    d.text((x + 8, y + 3), s, font=TAG, fill=(255, 255, 255))
    return w


# ---- header ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 124], fill=GOLD)
text(28, 12, "THE WORLD IN ONE DAY", KICK, (212, 178, 80))
text(28, 38, "FRIDAY 27 NOVEMBER 2026", TITLE, (255, 255, 255))
text(28, 96, "21 stories  ·  6 regions  ·  reported Friday 27 November 2026", SUB, (200, 210, 230))

# ---- lead: 3 big cards ----
leads = [
    ("MIDDLE EAST", RED, "Drone attack in Kuwait kills 2 Italians",
     "Two Italian defence technicians killed; Kuwait and Italy blame Iran. Tehran denies it."),
    ("TRADE", BLUE, "US tariffs hit back: 14 economies targeted",
     "China faces 20%, possibly 40%; EU, Japan and others reject the US justification."),
    ("HEALTH", TEAL, "Congo Ebola passes 12,000 cases",
     "12,021 cases, 5,904 deaths. Fighting in Ituri disrupts aid and contact tracing."),
]
lx = 28
for tag_s, col, head, body in leads:
    card(lx, 140, 312, 152)
    tag(lx + 12, 152, tag_s, col)
    y = 182
    for ln in wrap(head, HEAD, 288):
        y = text(lx + 12, y, ln, HEAD)
    for ln in wrap(body, BODY, 288):
        y = text(lx + 12, y + 1, ln, BODY, GREY)
    lx += 328

# ---- main grid: 12 stories, 2 columns x 6 ----
stories = [
    ("GAZA", RED, "Hamas weighs reply as Gaza strikes kill 10",
     "Hamas to consult factions on a reply."),
    ("SAUDI ARABIA", RED, "Jazan refinery hit; 1 worker killed",
     "Coalition blames the Houthis."),
    ("UKRAINE", BLUE, "Zelensky warns of mass strike on power grid",
     "Russia readying a major attack on energy."),
    ("USA / RUSSIA", BLUE, "Trump urges Putin to end aggression",
     "Trump pressed Putin in Shenzhen."),
    ("NORTH KOREA", PURPLE, "N. Korea reportedly halts aid to Russia",
     "Missile deliveries said paused."),
    ("EUROPE", NAVY, "EU delays €45bn Ukraine loan",
     "Budget and loan pushed to December."),
    ("EUROPE", NAVY, "De Cos picked as next ECB president",
     "Succeeds Lagarde on 7 February."),
    ("BRITAIN", NAVY, "UK contacts 100,000 reservists",
     "First such check since Cold War."),
    ("TRADE", ORANGE, "Black Friday: $13bn online forecast",
     "US online today seen near $13bn."),
    ("TRADE", ORANGE, "World sea trade: zero growth in 2026",
     "UNCTAD: chokepoints lift costs."),
    ("ASIA", GREEN, "Indonesia mine flood: 13 dead, 13 missing",
     "Illegal gold mine floods in West Java."),
    ("AFRICA", GREEN, "Egypt tanker fire kills 31 in Cairo",
     "Fuel tanker crash on Ring Road."),
]
y0, row_h = 306, 64
for i, (tag_s, col, head, body) in enumerate(stories):
    col_i, row_i = i % 2, i // 2
    x = 28 + col_i * 492
    y = y0 + row_i * row_h
    d.rectangle([x, y + 4, x + 6, y + 58], fill=col)
    d.text((x + 16, y), tag_s, font=TAG, fill=col)
    d.text((x + 16, y + 20), fit(head, BODY_B, 460), font=BODY_B, fill=INK)
    d.text((x + 16, y + 41), fit(body, BODY, 460), font=BODY, fill=GREY)

# ---- map band ----
my = 700
d.rectangle([28, my, 996, my + 148], fill=(255, 255, 255), outline=LINE, width=1)
text(44, my + 8, "WHERE IT HAPPENED — 27 NOVEMBER 2026", SMALL_B, NAVY)
# schematic continents (blobs, not a survey map)
mx, mw = 44, 936
d.rectangle([mx, my + 34, mx + mw, my + 132], fill=SEA)
for (bx, by, bw, bh) in [(60, 742, 190, 52), (170, 800, 70, 42), (470, 738, 100, 44),
                         (500, 788, 110, 52), (580, 730, 320, 66), (830, 812, 70, 28)]:
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=14, fill=LAND)


def proj(lon, lat):
    x = mx + (lon + 170) / 360.0 * mw
    y = my + 34 + (75 - lat) / 130.0 * 98
    return int(x), int(y)


# name, lon, lat, label dx, dy
dots = [
    ("Washington", -77, 39, 8, -7),
    ("London", -0.1, 51.5, -10, -22),
    ("Brussels", 4.3, 50.8, -62, 10),
    ("Kyiv", 30.5, 50.4, 8, -20),
    ("Kuwait", 47.9, 29.3, 8, -22),
    ("Gaza", 34.5, 31.5, -50, 12),
    ("Jazan", 42.5, 16.9, 8, -22),
    ("Congo", 23, -2, -58, 12),
    ("Bangkok", 100.5, 13.7, 8, -22),
    ("Jakarta", 106.8, -6.2, 8, 8),
    ("Beijing", 116.4, 39.9, -12, -22),
]
for name, lon, lat, ldx, ldy in dots:
    dx, dy = proj(lon, lat)
    d.ellipse([dx - 5, dy - 5, dx + 5, dy + 5], fill=RED, outline=(255, 255, 255), width=2)
    d.text((dx + ldx, dy + ldy), name, font=SMALL_B, fill=INK)

# ---- also / timeline ----
ay = 864
text(28, ay, "ALSO ON 27 NOVEMBER", SMALL_B, NAVY)
also = [
    "Bangkok refinery blast: 9 hurt, 3 critical",
    "Kim urges wider tactical nuclear deployment",
    "Hera probe: crater found on asteroid Dimorphos",
    "Colombia halts bid to join the BRICS bank",
    "Finland buys 160 CV90 vehicles for €2.8bn",
    "Nepal: thousands in shelters 90 days on",
]
yy = ay + 24
for i, s in enumerate(also):
    col_i, row_i = i % 2, i // 2
    x = 28 + col_i * 492
    y = yy + row_i * 22
    d.text((x, y), fit("•  " + s, SMALL, 470), font=SMALL, fill=INK)

# ---- footer ----
d.rectangle([0, 972, W, H], fill=NAVY)
d.text((28, 984), "Sources: AP · Reuters · BBC · The Guardian · Bloomberg · CNN · UNCTAD · 10things.news — all reported 27 Nov 2026.",
       font=FOOT, fill=(200, 210, 230))
d.text((28, 1004), "Original infographic, drawn for make.fun news-image-20261127. No AI-generated image; text drawn by program.",
       font=FOOT, fill=(160, 175, 200))

img.save(OUT, optimize=True)
print(OUT, os.path.getsize(OUT), "bytes")
