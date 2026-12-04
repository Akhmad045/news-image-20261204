#!/usr/bin/env python3
"""Draw the 4 December 2026 front page: one 1024x1024 newspaper image.

A cleaner, roomier second edition of the entry: three pictured leads with a
much bigger Kyiv lead, a world map with eleven city dots, a two-day
unfolding timeline, and a three-column grid of 39 further stories, for 42
dated, sourced stories in total across 21 regions and six continents.
Everything is drawn with Pillow primitives from the data tables below; the
script is deterministic, uses no network and no clock, so two runs give the
same bytes.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
OUT = Path(__file__).resolve().parent / "entry.png"

PAPER = (247, 242, 231)
INK = (22, 21, 19)
RED = (164, 31, 36)
NAVY = (31, 58, 95)
GREY = (107, 103, 94)
FAINT = (216, 210, 194)
SKY_DUSK = (38, 52, 88)
SKY_DUSK_LOW = (74, 88, 128)
SKY_SAND = (238, 214, 170)
SKY_PALE = (214, 226, 232)
MAP_FILL = (228, 216, 184)
MAP_EDGE = (138, 125, 95)
GOLD = (201, 162, 39)
GREEN = (46, 107, 52)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")


def face(path, size):
    return ImageFont.truetype(path, size)


def fit(d, text, path, size, limit):
    """Largest font at or below size that fits text inside limit pixels."""
    while size > 9:
        f = face(path, size)
        if d.textlength(text, font=f) <= limit:
            return f
        size -= 1
    return face(path, size)


def wrap(d, text, font, limit):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= limit:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# Each grid story: (headline, source, day, region). All 39 were first
# reported on 3 or 4 December 2026; late-3-December items are carried in
# the 4-December daily summaries, as the footer says.

GRID = [
    # column one: Europe, then the Middle East
    ("Paris hosts talks on Russia's shadow fleet", "europesays", "4 Dec", "France"),
    ("France, Germany launch nuclear steering group", "The Gaze", "3 Dec", "France"),
    ("Rubio: Russia 'not serious' about Ukraine peace", "WSJ", "3 Dec", "NATO"),
    ("Wargame: NATO would struggle to hold Baltics", "LTN", "4 Dec", "UK"),
    ("Germany summons Russian envoy over embassy hit", "Reuters", "3 Dec", "Germany"),
    ("UK opens new homeland defence command centre", "Reuters", "3 Dec", "UK"),
    ("Eurozone inflation eases to 3.7% in November", "Reuters", "4 Dec", "EU"),
    ("Allies weigh more shadow-fleet boardings", "Reuters", "4 Dec", "Europe"),
    ("Gaza boy drowns as storm floods 20,000 tents", "BBC", "4 Dec", "Gaza"),
    ("Israel opens Gaza to stabilisation force", "Reuters", "3 Dec", "Gaza"),
    ("Houthis claim Saudi gas plant, Jeddah port hit", "BBC", "3 Dec", "Saudi Arabia"),
    ("UN: Israel, Hezbollah may have committed war crimes", "BBC", "3 Dec", "Lebanon"),
    ("Lebanon arrests ex-Assad general over chemical arms", "BBC", "3 Dec", "Lebanon"),
    # column two: Africa, then Asia-Pacific, then the world
    ("Gambia votes Saturday; campaign ends, IEC ready", "AP", "3 Dec", "Gambia"),
    ("South Africa: 122 bodies found at funeral homes", "AP", "3 Dec", "South Africa"),
    ("Sudan: food prices put staples out of reach", "Reuters", "3 Dec", "Sudan"),
    ("UAE quits Sudan peace Quad", "Reuters", "3 Dec", "Sudan"),
    ("Kenya: Ol Pejeta chief held over guns, tusks", "Reuters", "3 Dec", "Kenya"),
    ("Japan, Philippines, Australia hold defence talks", "Phil. DND", "3 Dec", "Philippines"),
    ("China patrols; Japan scrambles jets over H-6", "Reuters", "3 Dec", "Japan"),
    ("Kim ends first China state visit, heads home", "AP", "3 Dec", "China"),
    ("MiniMax unveils M4 model on Huawei chips", "CNYes", "3 Dec", "China"),
    ("Japan to deploy long-range missiles Dec 11", "Japan Today", "3 Dec", "Japan"),
    ("China-linked hackers stole KMT chair's notes", "Apiiro", "4 Dec", "Taiwan"),
    ("US-Japan finance chiefs hold video talks on yen", "UDN", "4 Dec", "Japan"),
    ("El Nino, strongest on record, lasts to March", "WMO", "3 Dec", "World"),
    # column three: the Americas, then markets, then the world
    ("Trump signs permitting reform bill", "PBS", "3 Dec", "USA"),
    ("Trump grants 63 pardons, commutations", "White House", "3 Dec", "USA"),
    ("House sends Epstein files bill to Trump", "Euronews", "3 Dec", "USA"),
    ("US services index hits nine-month high", "ISM", "3 Dec", "USA"),
    ("Payrolls due Friday 13:30 GMT; Fed decides 9 Dec", "Cap. Street FX", "4 Dec", "USA"),
    ("Tesla discriminated against Black staff", "CNYes", "4 Dec", "USA"),
    ("Google plans $17bn Georgia data centre", "UDN", "4 Dec", "USA"),
    ("Gonzalez returns to Venezuela after exile", "SCMP", "3 Dec", "Venezuela"),
    ("Bitcoin dives below $52,000; $2bn liquidated", "CNYes", "3 Dec", "World"),
    ("Brent $92.94, WTI $84.36 as US output hits record", "CNYes", "3 Dec", "World"),
    ("Wall St mixed: Dow -0.20%, Nasdaq +0.34%", "Samso", "4 Dec", "USA"),
    ("Tech giants warn encryption at risk from AI", "PBS / FT", "3 Dec", "World"),
    ("Taiwan busts 6,426 fraud rings, seizes NT$24.3bn", "LTN", "4 Dec", "Taiwan"),
]

COLUMNS = [
    ("EUROPE  ·  MIDDLE EAST", GRID[0:13], NAVY),
    ("AFRICA  ·  ASIA-PACIFIC  ·  WORLD", GRID[13:26], GREEN),
    ("THE AMERICAS  ·  MARKETS", GRID[26:39], RED),
]

LEAD_MAIN = {
    "kicker": "KYIV  ·  UKRAINE",
    "headline": "Kyiv mourns as Russian strikes kill 33 in three days",
    "deck": "A third night of missiles and drones leaves the capital grieving.",
    "meta": "Reuters  ·  3 Dec  ·  Ukraine",
    "scene": "kyiv",
}

LEAD_SIDE = [
    {
        "kicker": "RIYADH  ·  SAUDI ARABIA",
        "headline": "Houthis strike central Riyadh; tanker hit near Hormuz",
        "deck": "A drone war reaches the Saudi capital.",
        "meta": "Reuters  ·  3 Dec  ·  Saudi Arabia",
        "scene": "riyadh",
    },
    {
        "kicker": "WASHINGTON  ·  USA",
        "headline": "Nvidia's Huang grilled over chips 'diverted' to China",
        "deck": "The chip chief faces Congress.",
        "meta": "SCMP  ·  3 Dec  ·  USA",
        "scene": "capitol",
    },
]

TIMELINE_EARLY = [
    ("Kyiv mourns as strikes kill 33 in three days", "Reuters"),
    ("Houthis strike Riyadh; tanker hit near Hormuz", "Reuters"),
    ("Huang grilled over chips 'diverted' to China", "SCMP"),
    ("Kim ends first China state visit, heads home", "AP"),
]

TIMELINE_TODAY = [
    ("Paris hosts talks on Russia's shadow fleet", "europesays"),
    ("Gaza boy drowns as storm floods 20,000 tents", "BBC"),
    ("Eurozone inflation eases to 3.7%", "Reuters"),
    ("Wall St mixed: Dow -0.20%, Nasdaq +0.34%", "Samso"),
]

# Stylised continents, drawn inside the map box (x 20..630, y 400..522).
CONTINENTS = [
    [(30, 415), (95, 400), (165, 404), (205, 418), (190, 440), (140, 455), (90, 450), (45, 432)],
    [(200, 398), (222, 393), (228, 402), (208, 408)],
    [(205, 462), (240, 456), (252, 472), (235, 498), (215, 490), (200, 472)],
    [(430, 402), (470, 394), (495, 402), (485, 416), (450, 418), (428, 410)],
    [(440, 426), (485, 422), (505, 436), (498, 462), (475, 478), (450, 465), (436, 442)],
    [(500, 398), (565, 390), (625, 398), (628, 414), (600, 432), (555, 438), (520, 426), (500, 410)],
    [(585, 468), (625, 462), (638, 474), (615, 488), (588, 482)],
]

# (x, y, label or None, label dx, label dy)
CITIES = [
    (120, 425, "WASHINGTON", -8, -14),
    (220, 470, None, 0, 0),
    (452, 404, "PARIS", -14, -13),
    (468, 398, None, 0, 0),
    (486, 400, "KYIV", 6, -12),
    (508, 420, "GAZA", 6, 2),
    (528, 432, "RIYADH", 6, -4),
    (478, 452, None, 0, 0),
    (560, 412, None, 0, 0),
    (600, 400, "BEIJING", -6, -13),
    (624, 404, None, 0, 0),
]


# ---------------------------------------------------------------- scenes
def paint_kyiv(d, x0, y0, x1, y1):
    """Dusk over Kyiv: dark sky, lit towers, smoke, one fire glow."""
    d.rectangle([x0, y0, x1, y1], fill=SKY_DUSK)
    d.rectangle([x0, y0 + (y1 - y0) * 2 // 3, x1, y1], fill=SKY_DUSK_LOW)
    towers = [(0, 46, 78), (52, 30, 96), (88, 58, 62), (152, 36, 88),
              (196, 50, 70), (252, 34, 98), (294, 44, 76), (346, 56, 64),
              (408, 38, 92), (454, 52, 72), (512, 40, 84), (560, 48, 66)]
    for bx, bw, bh in towers:
        tx = x0 + bx
        d.rectangle([tx, y1 - bh, tx + bw, y1], fill=(24, 28, 44))
        for wy in range(y1 - bh + 8, y1 - 6, 14):
            for wx in range(tx + 6, tx + bw - 4, 12):
                if (wx + wy) % 3 == 0:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=GOLD)
    # smoke columns rising from two hits, kept inside the frame
    for sx, sy, sr in [(x0 + 180, y1 - 80, 24), (x0 + 430, y1 - 68, 20)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 122, 130))
        d.ellipse([sx - sr + 8, sy - sr - 10, sx + sr + 8, sy + sr - 10],
                  fill=(140, 142, 150))
    # fire glow at the base of one tower
    d.ellipse([x0 + 400, y1 - 26, x0 + 452, y1 - 2], fill=(224, 110, 40))
    d.ellipse([x0 + 412, y1 - 18, x0 + 440, y1 - 2], fill=(245, 196, 66))
    # two searchlight beams
    d.polygon([(x0 + 90, y1), (x0 + 60, y0 + 8), (x0 + 78, y0 + 8)], fill=(235, 230, 190))
    d.polygon([(x0 + 520, y1), (x0 + 560, y0 + 8), (x0 + 576, y0 + 8)], fill=(235, 230, 190))


def paint_riyadh(d, x0, y0, x1, y1):
    """Desert dusk over Riyadh: sand sky, low towers, one missile streak."""
    d.rectangle([x0, y0, x1, y1], fill=SKY_SAND)
    d.rectangle([x0, y1 - 12, x1, y1], fill=(196, 164, 110))
    towers = [(6, 34, 18), (48, 26, 26), (84, 44, 20), (140, 30, 30),
              (180, 40, 22), (228, 26, 28), (262, 36, 18)]
    for bx, bw, bh in towers:
        tx = x0 + bx
        d.rectangle([tx, y1 - 12 - bh, tx + bw, y1 - 12], fill=(122, 96, 66))
        for wy in range(y1 - 12 - bh + 5, y1 - 14, 9):
            for wx in range(tx + 5, tx + bw - 3, 10):
                if (wx * 7 + wy) % 4 == 0:
                    d.rectangle([wx, wy, wx + 2, wy + 3], fill=(245, 222, 160))
    # tall tower with an arched crown, kept inside the frame
    tx = x0 + 296
    d.rectangle([tx, y1 - 50, tx + 30, y1 - 12], fill=(96, 74, 48))
    d.polygon([(tx, y1 - 50), (tx + 15, y1 - 54), (tx + 30, y1 - 50)],
              fill=(96, 74, 48))
    # missile streak and burst
    d.line([x0 + 30, y0 + 8, x0 + 140, y0 + 34], fill=(255, 255, 255), width=3)
    d.line([x0 + 30, y0 + 8, x0 + 140, y0 + 34], fill=(224, 110, 40), width=1)
    d.ellipse([x0 + 132, y0 + 26, x0 + 150, y0 + 44], fill=(245, 196, 66))
    d.ellipse([x0 + 138, y0 + 32, x0 + 144, y0 + 38], fill=(255, 255, 255))


def paint_capitol(d, x0, y0, x1, y1):
    """The US Capitol dome under a pale sky, with a chip at its foot."""
    d.rectangle([x0, y0, x1, y1], fill=SKY_PALE)
    d.rectangle([x0, y1 - 10, x1, y1], fill=(96, 140, 96))
    cx = (x0 + x1) // 2
    d.rectangle([cx - 70, y1 - 32, cx + 70, y1 - 10], fill=(240, 238, 230))
    for i in range(-3, 4):
        px = cx + i * 20
        d.rectangle([px - 3, y1 - 30, px + 3, y1 - 12], fill=(200, 196, 182))
    d.rectangle([cx - 78, y1 - 34, cx + 78, y1 - 30], fill=(240, 238, 230))
    d.pieslice([cx - 26, y1 - 52, cx + 26, y1 - 28], 180, 360, fill=(250, 248, 240))
    d.rectangle([cx - 2, y1 - 56, cx + 2, y1 - 50], fill=(180, 60, 50))
    d.rectangle([cx + 2, y1 - 55, cx + 14, y1 - 49], fill=(180, 60, 50))
    # a small chip, bottom right, for the semiconductor story
    qx, qy = x1 - 46, y1 - 38
    d.rectangle([qx, qy, qx + 28, qy + 28], fill=(30, 34, 44))
    d.rectangle([qx + 8, qy + 8, qx + 20, qy + 20], fill=GOLD)
    for px in (qx + 3, qx + 12, qx + 21):
        d.rectangle([px, qy - 4, px + 3, qy], fill=(180, 180, 180))
        d.rectangle([px, qy + 28, px + 3, qy + 32], fill=(180, 180, 180))


SCENES = {"kyiv": paint_kyiv, "riyadh": paint_riyadh, "capitol": paint_capitol}


# ---------------------------------------------------------------- page
def rule(d, x0, y, x1, color=INK, width=1):
    d.line([x0, y, x1, y], fill=color, width=width)


def draw_masthead(d):
    d.rectangle([14, 8, 1010, 12], fill=RED)
    rule(d, 14, 15, 1010)
    title = "THE WORLD IN ONE DAY"
    f = face(SERIF_B, 54)
    d.text(((W - d.textlength(title, font=f)) / 2, 22), title, font=f, fill=INK)
    date = "FRIDAY, 4 DECEMBER 2026"
    f = face(SANS_B, 28)
    d.text(((W - d.textlength(date, font=f)) / 2, 86), date, font=f, fill=RED)
    strap = "42 DATED STORIES  ·  21 REGIONS  ·  6 CONTINENTS  ·  EVERY STORY SOURCED"
    f = face(SANS_B, 13)
    d.text(((W - d.textlength(strap, font=f)) / 2, 118), strap, font=f, fill=NAVY)
    rule(d, 14, 136, 1010)


def draw_leads(d):
    # big Kyiv lead, left
    x0, x1 = 14, 664
    SCENES[LEAD_MAIN["scene"]](d, x0, 142, x1, 258)
    f = face(SANS_B, 11)
    d.text((x0, 262), LEAD_MAIN["kicker"], font=f, fill=RED)
    lines = wrap(d, LEAD_MAIN["headline"], face(SERIF_B, 26), x1 - x0)
    y = 278
    for line in lines[:2]:
        d.text((x0, y), line, font=face(SERIF_B, 26), fill=INK)
        y += 30
    deck_lines = wrap(d, LEAD_MAIN["deck"], face(SANS, 13), x1 - x0)
    y = 340
    for line in deck_lines[:1]:
        d.text((x0, y), line, font=face(SANS, 13), fill=(52, 50, 46))
        y += 16
    d.text((x0, 356), LEAD_MAIN["meta"], font=face(SANS_B, 11), fill=GREY)
    # two stacked side leads, right
    x0, x1 = 676, 1010
    tops = [142, 258]
    for lead, top in zip(LEAD_SIDE, tops):
        SCENES[lead["scene"]](d, x0, top, x1, top + 56)
        f = face(SANS_B, 10)
        d.text((x0, top + 60), lead["kicker"], font=f, fill=RED)
        lines = wrap(d, lead["headline"], face(SERIF_B, 15), x1 - x0)
        y = top + 76
        for line in lines[:2]:
            d.text((x0, y), line, font=face(SERIF_B, 15), fill=INK)
            y += 18
        d.text((x0, top + 112), lead["meta"], font=face(SANS_B, 10), fill=GREY)
    rule(d, 14, 374, 1010)


def draw_map(d):
    d.text((14, 382), "THE WORLD AT A GLANCE", font=face(SANS_B, 13), fill=INK)
    for poly in CONTINENTS:
        d.polygon(poly, fill=MAP_FILL, outline=MAP_EDGE)
    for x, y, label, dx, dy in CITIES:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=RED, outline=(255, 255, 255))
        if label:
            d.text((x + dx, y + dy), label, font=face(SANS_B, 9), fill=INK)
    legend = "KYIV  ·  PARIS  ·  BERLIN  ·  GAZA  ·  RIYADH  ·  NAIROBI  ·  DELHI  ·  BEIJING  ·  TOKYO  ·  WASHINGTON  ·  CARACAS"
    d.text((14, 526), legend, font=face(SANS, 9), fill=GREY)


def draw_timeline(d):
    x0 = 652
    d.text((x0, 382), "THE DAY UNFOLDS", font=face(SANS_B, 13), fill=INK)
    rows = ([("3 DEC", text) for text, _ in TIMELINE_EARLY]
            + [("4 DEC", text) for text, _ in TIMELINE_TODAY])
    y = 404
    for tag, text in rows:
        d.text((x0, y), tag, font=face(SANS_B, 11), fill=RED)
        line = fit(d, text, SANS_B, 11, 1010 - x0 - 52)
        d.text((x0 + 52, y), text, font=line, fill=INK)
        y += 16
    rule(d, 14, 546, 1010)


def draw_grid(d):
    xs = [14, 352, 690]
    widths = [332, 332, 320]
    y_head = 552
    for (head, stories, color), x0, w in zip(COLUMNS, xs, widths):
        d.text((x0, y_head), head, font=face(SANS_B, 12), fill=color)
        rule(d, x0, y_head + 18, x0 + w, color=color, width=2)
        y = 578
        for headline, source, day, region in stories:
            f = fit(d, headline, SANS_B, 13, w)
            d.text((x0, y), headline, font=f, fill=INK)
            meta = "%s  ·  %s  ·  %s" % (source, day, region.upper())
            d.text((x0, y + 15), meta, font=face(SANS, 9), fill=GREY)
            rule(d, x0, y + 27, x0 + w, color=FAINT)
            y += 30


def draw_footer(d):
    rule(d, 14, 968, 1010)
    nums = ("BY THE NUMBERS — 33 killed in Kyiv in three days  ·  Bitcoin below $52,000  ·  "
            "Brent $92.94  ·  Eurozone inflation 3.7%  ·  63 pardons signed")
    d.text((14, 974), nums, font=face(SANS_B, 12), fill=NAVY)
    check = ("DATE CHECK — Every story above happened or was first reported on 3–4 December 2026; "
             "late-3-December items are carried in the 4-December daily summaries. Each story "
             "names its source and its date. — The World in One Day · Friday 4 December 2026")
    lines = wrap(d, check, face(SANS, 10), 996)
    y = 992
    for line in lines[:2]:
        d.text((14, y), line, font=face(SANS, 10), fill=(52, 50, 46))
        y += 12


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_leads(d)
    draw_map(d)
    draw_timeline(d)
    draw_grid(d)
    draw_footer(d)
    return img


def main():
    img = build()
    img.save(OUT, format="PNG")
    blob = OUT.read_bytes()
    digest = hashlib.sha256(blob).hexdigest()
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (OUT, len(blob), img.width, img.height, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
