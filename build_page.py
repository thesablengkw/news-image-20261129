#!/usr/bin/env python3
"""news-image-20261129 S1 — build entry.png (1024x1024 broadsheet).

Fresh author, this session, from FACTS-S1.md (verified copy, supersedes
STORIES.md) and the locked archetype v43 iter2 prose spec. Pillow only.
Every text block is measured with real font metrics before drawing;
any text that does not fit its allotted lines is recorded in OVERFLOWS
instead of being clipped.
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 16  # outer margin
OVERFLOWS = []

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

IVORY = (246, 241, 229)
PAPER = (253, 251, 243)
CARD = (255, 253, 246)
INK = (22, 35, 58)
RED = (179, 38, 30)
MUTED = (90, 90, 82)
GOLD = (201, 162, 39)
BLUE = (31, 78, 121)
GREEN = (46, 125, 50)
TEAL = (0, 121, 107)
LINE = (180, 172, 150)
SEA = (168, 205, 219)
SKY = (214, 231, 240)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width, max_lines=None, tag=""):
    """Greedy word wrap by real pixel width. Records overflow if truncated."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        OVERFLOWS.append(f"{tag}: {len(lines)} lines, kept {max_lines}: {text[:60]}")
        lines = lines[:max_lines]
    return lines


def fit_one_line(d, text, fnt, width, tag=""):
    """True if the string fits on one line at this size."""
    if d.textlength(text, font=fnt) > width:
        OVERFLOWS.append(f"{tag}: 1-line overflow: {text[:60]}")
        return False
    return True


def badge(d, x, y, n, r=9):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED)
    f = font(SANS_B, 11)
    t = str(n)
    d.text((x + r - d.textlength(t, font=f) / 2, y + r - 7), t, font=f, fill=(255, 255, 255))


TAG_FILL = {"OFFICIAL": GREEN, "CONFIRMED": TEAL, "REPORTED": BLUE, "CLAIM": RED}


def tag_chip(d, x, y, tag, right_edge, pad=10, fsize=9):
    """Right-aligned status chip; returns its left x."""
    f = font(SANS_B, fsize)
    tw = d.textlength(tag, font=f) + pad
    x0 = right_edge - tw
    d.rounded_rectangle([x0, y, right_edge, y + 14], radius=3, fill=TAG_FILL[tag])
    d.text((x0 + pad / 2, y + 2), tag, font=f, fill=(255, 255, 255))
    return x0


# ---------------------------------------------------------------- data
HEROES = [
    dict(n=1, kicker="MADRID · SPAIN · ELECTION", tag="REPORTED",
         head="Spain turns right — PP wins, Vox enters government",
         key="PP 132 · VOX 52",
         body="Provisional, 99% in: PP 132, PSOE 116, Vox 52. PP+Vox 184 of 350 — a majority.",
         why="Far right in government — first since Franco.",
         chip="PROVISIONAL · 99% COUNTED",
         src="Source: Spain Interior Ministry"),
    dict(n=2, kicker="STRAIT OF HORMUZ · GULF · ENERGY", tag="CLAIM",
         head="Tankers on fire in Hormuz — Iran says mines",
         key="2M+ BARRELS",
         body="Iran claims two tankers hit mines Sunday — a 2M+ barrel supertanker off Khasab.",
         why="The oil chokepoint is mined and shut.",
         chip="REPORTED SUN",
         src="Source: Mehr/Tasnim via ANI, Anadolu"),
    dict(n=3, kicker="MYANMAR · ASIA · CONFLICT", tag="REPORTED",
         head="Myanmar toll passes 70 — wedding, market, school",
         key="70+ DEAD",
         body="Sunday toll: 21 dead at a Moe Bye wedding, 24 in Mrauk-U, 29 at a Magway school.",
         why="Genocide verdict: wedding, market, school.",
         chip="STRIKES 26–28 NOV · TOLL SUN",
         src="Source: AP, NUG"),
]

# row A = 4 across (shortest headlines), rows B/C = 3 across
SECONDARIES = [
    dict(n=4, kicker="TAIPEI · TAIWAN · POLITICS", tag="OFFICIAL",
         head="Taiwan: KMT 11, DPP 10", key="NUCLEAR YES 7.4M — CEC", icon="ballot"),
    dict(n=6, kicker="MELBOURNE · AUSTRALIA · POLITICS", tag="REPORTED",
         head="Labor's 12 years end", key="COALITION 58 — ABC", icon="parliament"),
    dict(n=7, kicker="ASADABAD · AFGHANISTAN · DISASTER", tag="OFFICIAL",
         head="School blast: 10 dead, 110 hurt", key="10 DEAD · 110 HURT — AP", icon="schoolblast"),
    dict(n=9, kicker="PIURA · PERU & ECUADOR · WEATHER", tag="REPORTED",
         head="El Niño floods two nations", key="143MM IN 24H — AP", icon="flood"),
    dict(n=5, kicker="KYIV · UKRAINE · WAR", tag="REPORTED",
         head="Drone war grinds on into Sunday", key="140 IN · 101 DOWN — UKR AIR FORCE", icon="drone"),
    dict(n=8, kicker="JERUSALEM · ISRAEL · POLITICS", tag="REPORTED",
         head="Unity talks open in Tel Aviv", key="TALKS BEGIN SUN — REUTERS", icon="talks"),
    dict(n=11, kicker="BERN · SWITZERLAND · POLITICS", tag="OFFICIAL",
         head="Swiss vote yes to looser arms exports", key="YES 54.3% — SWISS FSO", icon="swiss"),
    dict(n=10, kicker="GAZA CITY · GAZA · CONFLICT", tag="REPORTED",
         head="UN condemns Gaza clinic strike", key="CLINIC SHUT SUN — MSF", icon="clinic"),
    dict(n=12, kicker="VIENNA · AUSTRIA · ENERGY", tag="REPORTED",
         head="OPEC+ stalls on 2027 quotas", key="Q1 ROLLS OVER — REUTERS", icon="oil"),
    dict(n=13, kicker="MALIBU · USA · CULTURE", tag="CONFIRMED",
         head="Beach Boys' Mike Love dies, 85", key="DIED SAT NIGHT — AP", icon="guitar"),
]

STATS = [
    ("184", "PP+VOX SEATS / 350"),
    ("70+", "MYANMAR DEAD"),
    ("2M+", "BARRELS, HORMUZ TANKER"),
    ("140", "DRONES INTO UKRAINE"),
    ("10 / 110", "KUNAR DEAD / WOUNDED"),
    ("54.3%", "SWISS YES, ARMS EXPORTS"),
]

WIRE = [
    "Pakistan sends troops to Saudi Arabia under Mecca pact — AP. OFFICIAL.",
    "Houthis claim five attacks on Saudi sites in 48h — Euronews. CLAIM.",
    "Houthis offer ceasefire via Oman; Sanaa airport, ports in deal — AP.",
    "One Nation 20.1% first-preference in Victoria, ahead of Labor — VEC.",
    "UN mission sends condolences after Kunar school blast — UNAMA. OFFICIAL.",
    "Swiss back fireworks ban 59.8%; reject VAT rise, tax change — swissinfo.",
    "OPEC+ next ministerial meeting set for 6 June 2027 — Reuters. REPORTED.",
    "Zelensky: Russia fired 1,960+ drones at Ukraine in past week — Zelenskyy.",
]

TIMELINE = ("TIMELINE (UTC)  •  OVERNIGHT — 140 drones into Ukraine; 101 downed  •  "
             "00:21 — Taiwan count completes: KMT 11, DPP 10  •  MORNING — IRGC mine claim: "
             "supertanker hit off Khasab  •  DAY — Spain votes; Switzerland votes; Ecuador "
             "votes amid floods  •  EVENING — Spain provisional: PP 132; unity talks open in Tel Aviv")

DATECHECK = ("DATE CHECK — LEFT OUT ON PURPOSE: LA M5.0 quake — Sat 28 Nov · Georgia pro-EU rally — "
             "Sat 28 Nov · France recession — Fri 27 Nov · US bank failure — Fri 27 Nov · "
             "Black Friday $13.1B — Fri 28 Nov · Macy's 100th parade — Sat 28 Nov · "
             "Third Hormuz tanker — reported Mon 30 Nov, not Sunday · "
             "SCOTUS AR-15 argument is Wed 2 Dec, not today.")

LEGEND = ("HOW SURE — OFFICIAL: authorities or courts on record · CONFIRMED: two or more wires agree · "
          "REPORTED: one wire, witnesses or officials · CLAIM: one side's claim, unverified")

FOOTER = ("Every story happened or was first reported on Sunday 29 November 2026, and is dated "
          "on its card where it differs. No speculation shown as fact.")

# (lon, lat) per card number, for the dotted world map
PINS = {1: (-3.7, 40.4), 2: (56.5, 26.6), 3: (96.0, 20.0), 4: (121.5, 25.0),
        5: (30.5, 50.4), 6: (145.0, -37.8), 7: (71.1, 34.9), 8: (34.8, 32.1),
        9: (-80.6, -5.2), 10: (34.5, 31.5), 11: (7.4, 46.9), 12: (16.4, 48.2),
        13: (-118.7, 34.0)}
# manual offsets (dx, dy px) where true positions collide: Madrid/Bern, Kyiv/Vienna,
# Jerusalem/Gaza, Hormuz/Kunar — every pin must stay individually readable
PIN_OFF = {1: (-20, 14), 2: (14, -6), 5: (16, -10), 7: (16, -12),
           8: (-16, 2), 10: (11, 9), 11: (-11, 4), 12: (11, -7)}


# ---------------------------------------------------------------- icons
def draw_icon(d, kind, x, y, s=56):
    """Literal 56px icon per secondary card, drawn with primitives."""
    if kind == "ballot":  # ballot box + paper, Taiwan
        d.rectangle([x + 8, y + 26, x + 48, y + 50], fill=BLUE, outline=INK)
        d.rectangle([x + 20, y + 6, x + 36, y + 26], fill=(255, 255, 255), outline=INK)
        d.line([x + 23, y + 12, x + 27, y + 18, x + 33, y + 9], fill=RED, width=3)
        d.line([x + 8, y + 26, x + 48, y + 26], fill=INK, width=2)
    elif kind == "drone":  # quadcopter, Ukraine
        d.ellipse([x + 20, y + 20, x + 36, y + 36], fill=INK)
        for cx, cy in ((x + 8, y + 8), (x + 44, y + 8), (x + 8, y + 44), (x + 44, y + 44)):
            d.ellipse([cx - 6, cy - 3, cx + 6, cy + 3], fill=MUTED)
            d.line([cx, cy, x + 28, y + 28], fill=INK, width=2)
        d.ellipse([x + 24, y + 24, x + 32, y + 32], fill=RED)
    elif kind == "parliament":  # pediment + columns, Victoria
        d.polygon([(x + 4, y + 20), (x + 28, y + 6), (x + 52, y + 20)], fill=GOLD)
        for cx in (x + 10, x + 20, x + 30, x + 40):
            d.rectangle([cx, y + 22, cx + 5, y + 44], fill=INK)
        d.rectangle([x + 4, y + 44, x + 52, y + 50], fill=INK)
    elif kind == "schoolblast":  # schoolhouse + blast star, Kunar
        d.polygon([(x + 4, y + 24), (x + 16, y + 12), (x + 28, y + 24)], fill=RED)
        d.rectangle([x + 6, y + 24, x + 26, y + 46], fill=(255, 255, 255), outline=INK)
        d.rectangle([x + 12, y + 32, x + 20, y + 46], fill=BLUE)
        cx, cy = x + 44, y + 20
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([cx, cy, cx + 12 * math.cos(a), cy + 12 * math.sin(a)], fill=GOLD, width=3)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    elif kind == "talks":  # two figures + table + document, Israel
        d.ellipse([x + 10, y + 8, x + 20, y + 18], fill=INK)
        d.ellipse([x + 36, y + 8, x + 46, y + 18], fill=BLUE)
        d.polygon([(x + 8, y + 20), (x + 22, y + 20), (x + 20, y + 40), (x + 10, y + 40)], fill=INK)
        d.polygon([(x + 34, y + 20), (x + 48, y + 20), (x + 46, y + 40), (x + 36, y + 40)], fill=BLUE)
        d.rectangle([x + 20, y + 40, x + 36, y + 48], fill=(255, 255, 255), outline=INK)
        d.line([x + 23, y + 43, x + 33, y + 43], fill=RED, width=2)
    elif kind == "flood":  # house in water + waves, Peru/Ecuador
        d.polygon([(x + 10, y + 22), (x + 24, y + 10), (x + 38, y + 22)], fill=RED)
        d.rectangle([x + 12, y + 22, x + 36, y + 38], fill=(255, 255, 255), outline=INK)
        d.rectangle([x + 20, y + 28, x + 28, y + 38], fill=BLUE)
        for yy in (y + 42, y + 48):
            d.arc([x + 2, yy - 4, x + 18, yy + 4], 0, 180, fill=BLUE, width=3)
            d.arc([x + 20, yy - 4, x + 36, yy + 4], 0, 180, fill=BLUE, width=3)
            d.arc([x + 38, yy - 4, x + 54, yy + 4], 0, 180, fill=BLUE, width=3)
    elif kind == "clinic":  # clinic building + red cross, Gaza
        d.rectangle([x + 6, y + 14, x + 50, y + 48], fill=(255, 255, 255), outline=INK, width=2)
        d.rectangle([x + 24, y + 18, x + 32, y + 34], fill=RED)
        d.rectangle([x + 18, y + 23, x + 38, y + 29], fill=RED)
        d.rectangle([x + 22, y + 40, x + 34, y + 48], fill=BLUE)
        d.line([x + 6, y + 14, x + 50, y + 14], fill=INK, width=2)
    elif kind == "swiss":  # Swiss flag + ballot, Switzerland
        d.rectangle([x + 4, y + 6, x + 34, y + 36], fill=RED)
        d.rectangle([x + 16, y + 11, x + 22, y + 31], fill=(255, 255, 255))
        d.rectangle([x + 9, y + 18, x + 29, y + 24], fill=(255, 255, 255))
        d.rectangle([x + 34, y + 38, x + 52, y + 50], fill=BLUE, outline=INK)
        d.line([x + 38, y + 42, x + 42, y + 47, x + 48, y + 40], fill=(255, 255, 255), width=2)
    elif kind == "oil":  # barrel + derrick, OPEC+
        d.rectangle([x + 8, y + 22, x + 30, y + 50], fill=INK)
        d.rectangle([x + 8, y + 30, x + 30, y + 33], fill=GOLD)
        d.rectangle([x + 8, y + 40, x + 30, y + 43], fill=GOLD)
        d.polygon([(x + 38, y + 50), (x + 44, y + 8), (x + 50, y + 50)], outline=RED, width=2)
        d.line([x + 40, y + 30, x + 48, y + 30], fill=RED, width=2)
    elif kind == "guitar":  # guitar + sun/wave, Mike Love
        d.ellipse([x + 8, y + 28, x + 32, y + 50], fill=GOLD, outline=INK)
        d.ellipse([x + 16, y + 35, x + 24, y + 43], fill=INK)
        d.rectangle([x + 26, y + 12, x + 32, y + 32], fill=INK)
        d.ellipse([x + 40, y + 6, x + 52, y + 18], fill=RED)
        d.arc([x + 38, y + 40, x + 54, y + 50], 0, 180, fill=BLUE, width=3)


# ---------------------------------------------------------------- hero scenes (84px band, literal)
def hero_spain(d, x, y, w, h=84):
    # Spanish flag bands across the top, parliament seat bars below, ballot box right
    d.rectangle([x, y, x + w, y + 10], fill=RED)
    d.rectangle([x, y + 10, x + w, y + 20], fill=GOLD)
    d.rectangle([x, y + 20, x + w, y + 28], fill=RED)
    bars = [("PP 132", 132, BLUE), ("PSOE 116", 116, RED), ("VOX 52", 52, GREEN)]
    bx, by = x + 4, y + 36
    for label, seats, col in bars:
        bw = int((w - 110) * seats / 140)
        d.rectangle([bx, by, bx + bw, by + 11], fill=col)
        f = font(SANS_B, 10)
        d.text((bx + bw + 4, by), label, font=f, fill=INK)
        by += 15
    # ballot box
    d.rectangle([x + w - 52, y + 36, x + w - 8, y + 76], fill=BLUE, outline=INK)
    d.rectangle([x + w - 44, y + 22, x + w - 16, y + 36], fill=(255, 255, 255), outline=INK)
    d.line([x + w - 40, y + 27, x + w - 34, y + 33, x + w - 22, y + 24], fill=RED, width=3)


def hero_hormuz(d, x, y, w, h=84):
    # strait water, supertanker, mine, fire + smoke
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + 56, x + w, y + h], fill=SEA)
    for wx in range(x + 4, x + w - 10, 26):
        d.arc([wx, y + 62, wx + 18, y + 70], 0, 180, fill=(255, 255, 255), width=2)
        d.arc([wx + 10, y + 72, wx + 28, y + 80], 0, 180, fill=(255, 255, 255), width=2)
    # supertanker hull + bridge + funnel
    d.polygon([(x + 20, y + 48), (x + 250, y + 48), (x + 262, y + 58), (x + 20, y + 58)], fill=INK)
    d.rectangle([x + 200, y + 26, x + 232, y + 48], fill=(90, 90, 82))
    d.rectangle([x + 236, y + 32, x + 248, y + 48], fill=RED)
    for px in range(x + 36, x + 196, 18):
        d.rectangle([px, y + 40, px + 10, y + 48], fill=GOLD)
    # mine: spiked circle near the bow
    import math
    mx, my = x + 276, y + 44
    for k in range(8):
        a = k * math.pi / 4
        d.line([mx, my, mx + 11 * math.cos(a), my + 11 * math.sin(a)], fill=INK, width=2)
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=INK)
    # fire + smoke above midship
    fx = x + 110
    d.polygon([(fx, y + 48), (fx + 10, y + 22), (fx + 18, y + 36), (fx + 26, y + 18),
               (fx + 34, y + 36), (fx + 42, y + 48)], fill=(255, 140, 0))
    d.polygon([(fx + 10, y + 48), (fx + 18, y + 30), (fx + 26, y + 48)], fill=GOLD)
    for sx, sy, sr in ((fx + 8, y + 12, 7), (fx + 26, y + 6, 9), (fx + 42, y + 12, 6)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 115))


def hero_myanmar(d, x, y, w, h=84):
    # wedding venue (hall + gold rings) left, jets above, market stall + school right
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # jets: two side-profile silhouettes
    for jx, jy in ((x + 96, y + 8), (x + 176, y + 20)):
        d.ellipse([jx, jy, jx + 52, jy + 10], fill=INK)
        d.polygon([(jx + 18, jy + 8), (jx + 34, jy + 8), (jx + 28, jy + 22)], fill=INK)
        d.polygon([(jx + 44, jy), (jx + 52, jy - 8), (jx + 52, jy + 8)], fill=INK)
        d.line([jx - 12, jy + 5, jx - 2, jy + 5], fill=MUTED, width=2)
    # wedding hall
    d.polygon([(x + 8, y + 44), (x + 44, y + 26), (x + 80, y + 44)], fill=RED)
    d.rectangle([x + 12, y + 44, x + 76, y + 78], fill=(255, 255, 255), outline=INK)
    d.arc([x + 34, y + 58, x + 54, y + 78], 0, 180, fill=BLUE, width=2)
    d.ellipse([x + 36, y + 28, x + 44, y + 36], outline=GOLD, width=2)
    d.ellipse([x + 44, y + 28, x + 52, y + 36], outline=GOLD, width=2)
    for gx in (x + 18, x + 66):
        d.ellipse([gx, y + 50, gx + 5, y + 55], fill=GOLD)
    # market stall + schoolhouse, right
    d.rectangle([x + 210, y + 52, x + 248, y + 78], fill=(255, 255, 255), outline=INK)
    d.polygon([(x + 206, y + 52), (x + 252, y + 52), (x + 246, y + 40), (x + 212, y + 40)], fill=GREEN)
    d.rectangle([x + 258, y + 50, x + 296, y + 78], fill=(255, 255, 255), outline=INK)
    d.polygon([(x + 254, y + 50), (x + 277, y + 38), (x + 300, y + 50)], fill=RED)
    d.line([x + 277, y + 38, x + 277, y + 28], fill=INK, width=2)
    d.polygon([(x + 277, y + 28), (x + 287, y + 31), (x + 277, y + 34)], fill=GOLD)


# ---------------------------------------------------------------- dotted map
# coarse land ranges per row (72 cols, lon -180..180 step 5; 30 rows, lat 75..-55 step ~4.4)
LAND = [
    [(5, 24), (36, 38), (45, 70)], [(3, 26), (36, 39), (44, 71)],
    [(2, 27), (37, 40), (45, 71)], [(3, 27), (38, 41), (46, 70)],
    [(4, 26), (38, 42), (47, 69)], [(5, 25), (39, 43), (48, 68)],
    [(6, 24), (39, 44), (49, 67)], [(7, 23), (40, 44), (50, 66)],
    [(8, 22), (40, 44), (51, 65)], [(9, 21), (33, 45), (52, 64)],
    [(10, 20), (33, 46), (53, 63)], [(11, 19), (33, 47), (54, 62)],
    [(12, 18), (34, 47), (55, 61)], [(14, 17), (20, 27), (34, 46), (56, 60)],
    [(20, 28), (34, 45)], [(20, 28), (35, 44)], [(21, 28), (35, 43)],
    [(21, 27), (35, 42)], [(21, 27), (36, 41), (58, 66)],
    [(22, 26), (36, 40), (58, 67)], [(22, 26), (37, 40), (59, 67)],
    [(22, 25), (37, 39), (59, 66)], [(23, 25), (60, 65)],
    [(23, 25), (60, 64), (68, 69)], [(23, 24)], [(24, 24)],
    [(24, 24)], [(24, 24)], [], [],
]


def draw_map(d, x0, y0, mw, mh):
    cw, chh = mw / 72.0, mh / 30.0
    for r, ranges in enumerate(LAND):
        for c0, c1 in ranges:
            for c in range(c0, c1 + 1):
                cx = x0 + (c + 0.5) * cw
                cy = y0 + (r + 0.5) * chh
                d.ellipse([cx - 1.4, cy - 1.4, cx + 1.4, cy + 1.4], fill=(150, 145, 125))
    for n, (lon, lat) in sorted(PINS.items()):
        px = x0 + (lon + 180) / 360.0 * mw
        py = y0 + (75 - lat) / 130.0 * mh
        dx, dy = PIN_OFF.get(n, (0, 0))
        qx, qy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([px, py, qx, qy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED, outline=(255, 255, 255), width=1)
        f = font(SANS_B, 10)
        t = str(n)
        d.text((qx - d.textlength(t, font=f) / 2, qy - 6), t, font=f, fill=(255, 255, 255))
    return len(PINS)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)
    x0, x1 = M, W - M
    y = 8

    # ---- masthead
    f_title = font(SERIF_B, 44)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_title)) / 2, y), title, font=f_title, fill=INK)
    y += 48
    f_date = font(SERIF_B, 24)
    date = "Sunday 29 November 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, y), date, font=f_date, fill=RED)
    y += 30
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 6

    # ---- stat strip: 6 numbers
    colw = (x1 - x0) / 6.0
    f_num = font(SERIF_B, 25)
    f_lab = font(SANS_B, 10)
    for i, (num, lab) in enumerate(STATS):
        cx = x0 + colw * i + colw / 2
        d.text((cx - d.textlength(num, font=f_num) / 2, y), num, font=f_num, fill=INK)
        d.text((cx - d.textlength(lab, font=f_lab) / 2, y + 30), lab, font=f_lab, fill=MUTED)
        if i:
            d.line([x0 + colw * i, y + 2, x0 + colw * i, y + 42], fill=LINE, width=1)
    y += 46
    d.line([x0, y, x1, y], fill=INK, width=1)
    y += 6
    hero_y = y

    # ---- heroes: 3 across, height 330
    hero_w = 325
    hero_h = 330
    gap = 8
    for i, hro in enumerate(HEROES):
        hx = x0 + i * (hero_w + gap)
        d.rectangle([hx, hero_y, hx + hero_w, hero_y + hero_h], fill=CARD, outline=LINE, width=1)
        d.rectangle([hx, hero_y, hx + hero_w, hero_y + 4], fill=RED)
        iy = hero_y + 10
        ix = hx + 8
        iw = hero_w - 16
        # kicker + badge + tag
        badge(d, ix, iy - 1, hro["n"])
        f_kick = font(SANS_B, 10)
        tag_x = tag_chip(d, ix, iy, hro["tag"], hx + hero_w - 8)
        kick = hro["kicker"]
        if d.textlength(kick, font=f_kick) > tag_x - ix - 24:
            OVERFLOWS.append(f"hero{hro['n']} kicker too long vs tag")
            kick = kick.split(" · ")[0] + " · " + kick.split(" · ")[-1]
        d.text((ix + 22, iy), kick, font=f_kick, fill=MUTED)
        iy += 20
        # illustration band 84
        if hro["n"] == 1:
            hero_spain(d, ix, iy, iw)
        elif hro["n"] == 2:
            hero_hormuz(d, ix, iy, iw)
        else:
            hero_myanmar(d, ix, iy, iw)
        iy += 84 + 4
        # headline 35px, max 3 lines
        f_head = font(SERIF_B, 35)
        for ln in wrap(d, hro["head"], f_head, iw, max_lines=3, tag=f"hero{hro['n']} head"):
            d.text((ix, iy), ln, font=f_head, fill=INK)
            iy += 36
        # key number 30px red
        f_key = font(SERIF_B, 30)
        fit_one_line(d, hro["key"], f_key, iw, tag=f"hero{hro['n']} key")
        d.text((ix, iy), hro["key"], font=f_key, fill=RED)
        iy += 32
        # body 15px, max 2 lines
        f_body = font(SANS, 15)
        for ln in wrap(d, hro["body"], f_body, iw, max_lines=2, tag=f"hero{hro['n']} body"):
            d.text((ix, iy), ln, font=f_body, fill=INK)
            iy += 17
        # WHY 13px bold, 1 line (red, no prefix — position + colour mark it)
        f_why = font(SANS_B, 13)
        fit_one_line(d, hro["why"], f_why, iw, tag=f"hero{hro['n']} why")
        d.text((ix, iy), hro["why"], font=f_why, fill=RED)
        iy += 15
        # chip + source
        f_chip = font(SANS_B, 10)
        d.text((ix, iy), hro["chip"], font=f_chip, fill=RED)
        iy += 12
        f_src = font(SANS, 10)
        d.text((ix, iy), hro["src"], font=f_src, fill=MUTED)

    y = hero_y + hero_h + 8

    # ---- secondaries: rows 4 + 3 + 3, height 92
    sec_h = 92
    rows = [SECONDARIES[0:4], SECONDARIES[4:7], SECONDARIES[7:10]]
    for ri, row in enumerate(rows):
        n = len(row)
        cw = (x1 - x0 - gap * (n - 1)) / n
        for i, card in enumerate(row):
            cx0 = x0 + i * (cw + gap)
            d.rectangle([cx0, y, cx0 + cw, y + sec_h], fill=CARD, outline=LINE, width=1)
            # kicker line: badge + kicker + right tag chip
            ky = y + 6
            badge(d, cx0 + 6, ky - 1, card["n"])
            tag_left = tag_chip(d, cx0 + 6, ky, card["tag"], cx0 + cw - 6,
                                pad=6 if ri == 0 else 10, fsize=8 if ri == 0 else 9)
            f_kick = font(SANS_B, 8 if ri == 0 else 9)
            kick = card["kicker"]
            kw = tag_left - (cx0 + 26)
            if d.textlength(kick, font=f_kick) > kw:
                OVERFLOWS.append(f"card{card['n']} kicker 1-line overflow ({kick})")
                while d.textlength(kick, font=f_kick) > kw and " · " in kick:
                    parts = kick.split(" · ")
                    kick = " · ".join(parts[:-1])
            d.text((cx0 + 26, ky), kick, font=f_kick, fill=MUTED)
            # icon left, headline right; key line full width below
            draw_icon(d, card["icon"], cx0 + 6, y + 20)
            tx = cx0 + 68
            tw = cx0 + cw - 6 - tx
            f_head = font(SERIF_B, 24)
            hy = y + 20
            for ln in wrap(d, card["head"], f_head, tw, max_lines=2, tag=f"card{card['n']} head"):
                d.text((tx, hy), ln, font=f_head, fill=INK)
                hy += 26
            f_key = font(SANS_B, 13)
            fit_one_line(d, card["key"], f_key, cw - 12, tag=f"card{card['n']} key")
            d.text((cx0 + 6, y + 78), card["key"], font=f_key, fill=RED)
        y += sec_h + 6
    y -= 6  # last gap not needed
    y += 6

    # ---- bottom: wire (left) + map (right)
    bot_y = y
    wire_w = 560
    map_x = x0 + wire_w + 12
    map_w = x1 - map_x
    f_sec = font(SANS_B, 13)
    d.text((x0, bot_y), "ALSO ON SUNDAY", font=f_sec, fill=RED)
    d.text((map_x, bot_y), "WHERE IT HAPPENED — 13 STORIES PINNED", font=f_sec, fill=RED)
    by = bot_y + 16
    f_wire = font(SANS, 14)
    for i, line in enumerate(WIRE):
        txt = f"{i + 1}. {line}"
        lines = wrap(d, txt, f_wire, wire_w - 4, max_lines=1, tag=f"wire{i + 1}")
        d.text((x0, by), lines[0] if lines else "", font=f_wire, fill=INK)
        by += 16
    npins = draw_map(d, map_x, by - 16 * 8 + 2, map_w, 16 * 8 - 4)
    y = by + 4

    # ---- timeline
    f_tl = font(SANS, 12)
    for ln in wrap(d, TIMELINE, f_tl, x1 - x0, max_lines=2, tag="timeline"):
        d.text((x0, y), ln, font=f_tl, fill=INK)
        y += 14
    y += 2

    # ---- date check (boxed)
    f_dc = font(SANS, 11)
    dc_lines = wrap(d, DATECHECK, f_dc, x1 - x0 - 12, max_lines=3, tag="datecheck")
    box_h = len(dc_lines) * 13 + 8
    d.rectangle([x0, y, x1, y + box_h], outline=RED, width=1)
    dy = y + 4
    for ln in dc_lines:
        d.text((x0 + 6, dy), ln, font=f_dc, fill=INK)
        dy += 13
    y += box_h + 4

    # ---- legend
    f_leg = font(SANS, 11)
    for ln in wrap(d, LEGEND, f_leg, x1 - x0, max_lines=2, tag="legend"):
        d.text((x0, y), ln, font=f_leg, fill=INK)
        y += 13
    y += 2

    # ---- footer
    f_ft = font(SANS, 10)
    for ln in wrap(d, FOOTER, f_ft, x1 - x0, max_lines=2, tag="footer"):
        d.text((x0, y), ln, font=f_ft, fill=MUTED)
        y += 12

    if y > H - 4:
        OVERFLOWS.append(f"page bottom overflow: content ends y={y}, limit {H - 4}")
    return img, npins, y


def main():
    img, npins, end_y = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print(f"entry.png {size} bytes sha256 {sha}")
    print(f"size {img.size} end_y {end_y} pins {npins}/13")
    print(f"overflows {len(OVERFLOWS)} {OVERFLOWS}")
    # 300px preview + NEAREST x3 zooms
    prev = img.resize((300, 300), Image.LANCZOS)
    prev.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview-300.png"))
    top = prev.crop((0, 0, 300, 150)).resize((900, 450), Image.NEAREST)
    top.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zoom300-top.png"))
    bot = prev.crop((0, 150, 300, 300)).resize((900, 450), Image.NEAREST)
    bot.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zoom300-bottom.png"))
    print("preview + zooms written")


if __name__ == "__main__":
    main()
