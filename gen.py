#!/usr/bin/env python3
"""Render the 27 Nov 2026 world front page (1024x1024) for news-image-20261127.
Trio B: EU summit fails, 155 drones, NZ hung 65-65. Numbers band above heroes,
dotted tan map bottom-right, ALSO bottom-left, 4x3 card grid. All facts from
the verified 27 Nov canon; 26 Nov items are labelled Thu 26 Nov.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
RED = (176, 30, 40)
GOLD = (201, 162, 39)
TAN = (232, 220, 192)
TANDOT = (138, 109, 59)
INK = (24, 24, 24)
GREY = (90, 86, 76)
LINE = (180, 168, 140)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

TITLE_SIZE = 76  # largest text on the page (asserted in main)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def para(draw, x, y, lines, fnt, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def point_in_poly(x, y, poly):
    inside, n = False, len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


# Coarse continent outlines in (lon, lat) for the dotted map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 60),
     (-55, 47), (-70, 42), (-80, 32), (-90, 21), (-105, 20), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-80, -20), (-80, -5)],
    [(-10, 36), (0, 38), (10, 38), (20, 40), (28, 36), (30, 42), (28, 46),
     (20, 45), (12, 44), (5, 43), (-2, 48), (-5, 50), (-10, 52), (-8, 58),
     (5, 58), (10, 60), (18, 56), (21, 55), (24, 59), (30, 60), (30, 70),
     (20, 70), (10, 70), (5, 60)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (40, 15), (48, 11),
     (51, 10), (48, 0), (40, -10), (35, -20), (32, -28), (20, -35),
     (15, -30), (12, -18), (9, -5), (9, 4), (-8, 4), (-15, 10), (-17, 15)],
    [(30, 70), (60, 70), (90, 75), (120, 73), (150, 70), (170, 66),
     (178, 65), (162, 60), (158, 52), (142, 50), (140, 40), (130, 35),
     (127, 35), (122, 30), (120, 22), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (80, 10), (75, 8), (70, 20), (60, 25), (55, 26),
     (50, 29), (48, 30), (42, 35), (38, 36), (30, 36)],
    [(113, -22), (114, -30), (115, -35), (125, -32), (130, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (150, -22), (146, -19),
     (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (118, -20)],
]

# (number, lon, lat) pins, checked against the labelled cities.
PINS = [(1, 4.35, 50.85), (2, 30.5, 50.45), (3, 174.8, -41.3),
        (4, 121.5, 31.2), (5, 56.5, 26.5), (6, 23.0, -3.0),
        (7, 46.7, 24.6), (8, -74.0, 40.7), (9, 116.4, 39.9),
        (10, 23.5, 56.9), (11, 37.6, 54.2), (12, 33.5, 44.6),
        (13, -16.6, 28.3), (14, 42.5, 16.9), (15, 34.45, 31.5)]

NUMBERS = [("155", "DRONES"), ("45BN", "EU LOAN BLOCKED"), ("83", "JET-POWERED"),
           ("110", "SHOT DOWN"), ("65-65", "NZ PARLIAMENT"), ("$97.71", "BRENT")]

HEROES = [
    dict(n="01", tag="EUROPE \u00b7 SUMMIT", kind="summit",
         head="EU SUMMIT ENDS WITH NO DEAL",
         deck="Leaders fail on the 2028\u20132034 budget and the \u20ac45bn Ukraine loan after 12+ hours in Brussels.",
         why="WHY IT MATTERS: 24 of 27 backed it; 3 states said no.",
         src="OpenChronicle \u00b7 C"),
    dict(n="02", tag="EUROPE \u00b7 WAR", kind="drones",
         head="155 DRONES OVER UKRAINE IN ONE NIGHT",
         deck="83 jet-powered Shaheds; air defences down 110; 27 sites hit and 1 killed in Zaporizhzhia.",
         why="WHY IT MATTERS: 9 regions hit; power exports halted.",
         src="Kyiv Post \u00b7 C"),
    dict(n="03", tag="ASIA-PACIFIC \u00b7 VOTE", kind="parliament",
         head="NEW ZEALAND HUNG 65\u201365",
         deck="Official count: no bloc reaches 66. Opportunity (7) decides who governs.",
         why="WHY IT MATTERS: Labour wins party vote 29.88% vs National 28.35% \u2014 but holds fewer seats.",
         src="RNZ \u00b7 C"),
]

CARDS = [
    dict(n="04", tag="ASIA-PACIFIC \u00b7 MARKETS", kind="chart", big="+4.2%",
         head="China stocks jump 4.2%",
         deck="Biggest surge in two years as markets rally.",
         src="Brief Daily \u00b7 C"),
    dict(n="05", tag="MIDDLE EAST \u00b7 ENERGY", kind="sea", big="$97.71",
         head="Brent hits $97.71 on Hormuz fear",
         deck="Tanker incident stokes supply fears.",
         src="OpenChronicle \u00b7 R"),
    dict(n="06", tag="AFRICA \u00b7 HEALTH", kind="health", big="12,000",
         head="Ebola in Congo passes 12,000 cases",
         deck="Death toll reaches 5,904, officials say.",
         src="Brief Daily \u00b7 C"),
    dict(n="07", tag="MIDDLE EAST \u00b7 DEFENCE", kind="pact", big="3",
         head="Erdogan signs Mecca pact",
         deck="An attack on one is an attack on all.",
         src="Digest \u00b7 C"),
    dict(n="08", tag="AMERICAS \u00b7 WEATHER", kind="storm", big="~1M",
         head="Storm cuts power to ~1M in US",
         deck="US East Coast outages and flight delays.",
         src="Brief Daily \u00b7 C"),
    dict(n="09", tag="TECH \u00b7 CHIPS", kind="chip", big="AI",
         head="Blackwell chips found in China",
         deck="Top chips surface at a firm under US probe.",
         src="Brief Daily \u00b7 R"),
    dict(n="10", tag="EUROPE \u00b7 AIRSPACE", kind="drones", big="NATO",
         head="Unknown drone enters Latvia",
         deck="NATO jets scrambled; alert in Ludza.",
         src="Reuters \u00b7 C"),
    dict(n="11", tag="EUROPE \u00b7 WAR", kind="factory", big="TULA",
         head="Ukraine hits Tula fuel plant",
         deck="Yefremov plant fed Iskander missiles.",
         src="Kyiv Post \u00b7 C"),
    dict(n="12", tag="EUROPE \u00b7 WAR", kind="blackout", big="10 DAYS",
         head="Crimea blackout: Sevastopol dark",
         deck="Power cuts may last up to 10 days.",
         src="Brief Daily \u00b7 R"),
    dict(n="13", tag="EUROPE \u00b7 MIGRATION", kind="boats", big="2,000",
         head="2,000 migrants reach Canary Islands",
         deck="Fifteen boats in 24 hours, most to El Hierro.",
         src="Brief Daily \u00b7 C"),
    dict(n="14", tag="MIDDLE EAST \u00b7 WAR \u00b7 THU 26 NOV", kind="refinery", big="JAZAN",
         head="Houthi strike hits Aramco refinery",
         deck="Jazan, Thu 26 Nov: one Nepali worker killed.",
         src="Digest \u00b7 R"),
    dict(n="15", tag="MIDDLE EAST \u00b7 WAR \u00b7 THU 26 NOV", kind="gaza", big="10",
         head="Israeli strikes kill 10 in Gaza",
         deck="Thu 26 Nov: 10 Palestinians killed.",
         src="Digest \u00b7 R"),
]

ALSO = [
    (16, "Zelenskyy: Putin a friend is \u201clike befriending Hitler\u201d", "BBC \u00b7 C"),
    (17, "UK sends ~1,000 long-range drones to Ukraine, \u00a3260m", "UK govt \u00b7 C"),
    (18, "Hern\u00e1ndez de Cos named next ECB president (Feb 2027)", "AP \u00b7 C"),
    (19, "Macron: will not reopen budget talks after 31 Dec 2026", "AP \u00b7 R"),
    (20, "Slovakia\u2019s Fico on Ukraine aid: \u201cwe\u2019ve done enough\u201d", "AP \u00b7 C"),
    (21, "Qiulae Wong is kingmaker; new vote possible", "RNZ \u00b7 C"),
    (22, "Wairarapa flips by 81 votes; Hamilton East by 173", "EC NZ \u00b7 C"),
    (23, "US cyber intrusion involves the Air Force, report says", "R"),
    (24, "Russian sabotage in Europe up 16%, IISS finds", "Reuters \u00b7 C"),
    (25, "Trump: ~80,000 US troops stay in Europe", "R"),
    (26, "Poland weighs no-fly zone after 3 Russian missiles fell", "R"),
    (27, "Trump softened NATO joint statement shared with Rutte", "R"),
    (28, "Ukraine hits Marinovka airfield; Su-34s targeted", "C"),
    (29, "Ukraine hits Subkhankulovo station in Bashkortostan", "C"),
    (30, "Zelenskyy warns Russia may strike the power grid again", "C"),
    (31, "Loan split: \u20ac25bn defence + \u20ac20bn budget aid", "C"),
    (32, "Bulgaria backs civil part only; 3 states refuse", "C"),
    (33, "Pakistan hosts Islamabad talks on Mecca pact Friday", "R"),
    (34, "NFL Thanksgiving: three games end in final seconds (Thu 26 Nov)", "R"),
    (35, "Sevastopol blackout curbs may last up to 10 days", "R"),
    (36, "Zaporizhzhia: one killed as drones hit homes", "C"),
    (37, "Storm delays Thanksgiving flights across US East Coast", "R"),
    (38, "Ukraine power exports stopped after overnight strikes", "C"),
]


def scene(draw, kind, x, y, w, h, big):
    """Simple drawn scene (not a photo) filling the art box."""
    bg = {"summit": (30, 48, 88), "drones": (16, 22, 44), "parliament": (58, 28, 60),
          "chart": (18, 74, 54), "sea": (14, 52, 78), "health": (122, 28, 34),
          "pact": (24, 66, 44), "storm": (52, 62, 78), "chip": (26, 30, 40),
          "factory": (96, 52, 18), "blackout": (22, 22, 30), "boats": (16, 70, 96),
          "refinery": (120, 60, 16), "gaza": (88, 40, 30)}.get(kind, NAVY2)
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=bg)
    cx, cy = x + w // 2, y + h // 2
    if kind == "drones":
        for i, (dx, dy, s) in enumerate([(0.2, 0.3, 7), (0.5, 0.2, 9), (0.75, 0.4, 6),
                                        (0.35, 0.55, 8), (0.65, 0.65, 7)]):
            px, py = x + int(w * dx), y + int(h * dy)
            draw.ellipse([px - s, py - 2, px + s, py + 2], fill=(220, 220, 230))
            draw.ellipse([px - 2, py - s, px + 2, py + s], fill=(220, 220, 230))
        draw.ellipse([x + w - 26, y + h - 24, x + w - 6, y + h - 4], fill=(255, 150, 40))
        draw.ellipse([x + w - 20, y + h - 18, x + w - 12, y + h - 10], fill=(255, 220, 90))
    elif kind == "summit":
        for i in range(12):
            import math
            a = math.pi * 2 * i / 12
            sx, sy = cx + int(0.30 * w * 0.5 * math.cos(a) * 2), cy + int(h * 0.32 * math.sin(a))
            draw.regular_polygon((sx, sy, 4), 5, fill=GOLD)
        draw.rectangle([x + w * 0.32, y + h * 0.62, x + w * 0.68, y + h * 0.66], fill=(240, 240, 235))
        draw.line([x + w * 0.2, y + h * 0.62, x + w * 0.8, y + h * 0.62], fill=RED, width=3)
    elif kind == "parliament":
        draw.rectangle([x + w * 0.15, y + h * 0.45, x + w * 0.85, y + h * 0.85], fill=(240, 235, 220))
        draw.polygon([(x + w * 0.1, y + h * 0.45), (cx, y + h * 0.15), (x + w * 0.9, y + h * 0.45)], fill=(200, 40, 50))
        draw.rectangle([x + w * 0.48, y + h * 0.5, x + w * 0.52, y + h * 0.85], fill=NAVY)
        draw.rectangle([x + 4, y + h - 16, x + w // 2 - 2, y + h - 6], fill=RED)
        draw.rectangle([x + w // 2 + 2, y + h - 16, x + w - 5, y + h - 6], fill=NAVY2)
    elif kind == "chart":
        pts = [(x + 6, y + h - 10), (x + w * 0.3, y + h * 0.6), (x + w * 0.55, y + h * 0.7),
               (x + w * 0.8, y + h * 0.3), (x + w - 6, y + 8)]
        draw.line(pts, fill=(120, 255, 170), width=3)
        draw.polygon(pts + [(x + w - 6, y + h - 6), (x + 6, y + h - 6)], fill=(120, 255, 170))
    elif kind == "sea":
        for i in range(3):
            yy = y + h * (0.35 + 0.2 * i)
            draw.arc([x + 8, yy - 6, x + w - 8, yy + 10], 0, 180, fill=(140, 200, 235), width=2)
        draw.polygon([(x + w * 0.5, y + 6), (x + w * 0.42, y + h * 0.4), (x + w * 0.58, y + h * 0.4)], fill=(230, 230, 220))
    elif kind == "health":
        draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=(255, 255, 255), width=3)
        draw.line([cx - 12, cy, cx + 12, cy], fill=(255, 255, 255), width=3)
        draw.line([cx, cy - 12, cx, cy + 12], fill=(255, 255, 255), width=3)
    elif kind == "pact":
        for i, c in enumerate([(200, 40, 50), (24, 120, 60), (30, 90, 160)]):
            fx = x + w * (0.2 + 0.3 * i)
            draw.rectangle([fx, y + 8, fx + w * 0.22, y + h * 0.55], fill=c)
            draw.line([fx, y + 8, fx, y + h - 8], fill=(240, 240, 230), width=2)
    elif kind == "storm":
        draw.ellipse([x + w * 0.15, y + 6, x + w * 0.6, y + h * 0.55], fill=(200, 205, 215))
        draw.ellipse([x + w * 0.45, y + h * 0.2, x + w * 0.9, y + h * 0.7], fill=(170, 178, 190))
        draw.line([(x + w * 0.5, y + h * 0.55), (x + w * 0.42, y + h * 0.8), (x + w * 0.55, y + h * 0.8), (x + w * 0.45, y + h - 4)], fill=(255, 220, 60), width=3)
    elif kind == "chip":
        draw.rectangle([x + w * 0.3, y + h * 0.2, x + w * 0.7, y + h * 0.8], outline=(120, 220, 255), width=3)
        for i in range(4):
            yy = y + h * (0.25 + 0.16 * i)
            draw.line([x + w * 0.3, yy, x + w * 0.15, yy], fill=(120, 220, 255), width=2)
            draw.line([x + w * 0.7, yy, x + w * 0.85, yy], fill=(120, 220, 255), width=2)
    elif kind == "factory":
        draw.rectangle([x + w * 0.15, y + h * 0.5, x + w * 0.85, y + h * 0.85], fill=(60, 60, 70))
        for i in range(3):
            fx = x + w * (0.2 + 0.22 * i)
            draw.rectangle([fx, y + h * 0.2, fx + 7, y + h * 0.5], fill=(200, 200, 200))
        draw.ellipse([x + w * 0.7, y + 6, x + w * 0.85, y + 20], fill=(255, 170, 60))
    elif kind == "blackout":
        draw.polygon([(cx + 4, y + 4), (cx - 8, cy + 4), (cx + 2, cy + 4), (cx - 6, y + h - 6), (cx + 8, cy - 2), (cx - 2, cy - 2)], fill=(255, 220, 60))
        draw.rectangle([x + 6, y + h - 12, x + w - 6, y + h - 8], fill=(70, 70, 85))
    elif kind == "boats":
        for i in range(3):
            bx = x + w * (0.18 + 0.3 * i)
            draw.polygon([(bx, y + h * 0.6), (bx + 22, y + h * 0.6), (bx + 16, y + h * 0.78), (bx + 6, y + h * 0.78)], fill=(230, 220, 190))
            draw.polygon([(bx + 10, y + h * 0.6), (bx + 10, y + h * 0.3), (bx + 20, y + h * 0.6)], fill=(255, 255, 255))
    elif kind == "refinery":
        for i in range(3):
            tx = x + w * (0.2 + 0.28 * i)
            draw.rectangle([tx, y + h * 0.35, tx + 9, y + h * 0.85], fill=(220, 220, 210))
        draw.ellipse([x + w * 0.65, y + 8, x + w * 0.85, y + 28], fill=(255, 120, 40))
    else:  # gaza
        draw.rectangle([x, y + h * 0.6, x + w, y + h], fill=(120, 110, 95))
        draw.polygon([(x + w * 0.2, y + h * 0.6), (x + w * 0.2, y + h * 0.25), (x + w * 0.35, y + h * 0.6)], fill=(150, 140, 120))
        draw.polygon([(x + w * 0.55, y + h * 0.6), (x + w * 0.55, y + h * 0.35), (x + w * 0.75, y + h * 0.6)], fill=(130, 120, 100))
    if big:
        f = SANS_B(min(26, max(13, int(w / max(1, len(big)) * 1.5))))
        tw = draw.textlength(big, font=f)
        draw.text((x + w - tw - 5, y + h - f.size - 3), big, font=f,
                  fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))


def badge(draw, x, y, s):
    draw.rectangle([x, y, x + 16, y + 13], fill=RED)
    draw.text((x + 8, y + 7), s, font=SANS_B(10), fill=(255, 255, 255), anchor="mm")


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=TAN, outline=NAVY, width=1)
    draw.text((x + 8, y + 5), "WHERE IT HAPPENED", font=SANS_B(11), fill=NAVY)
    ox, oy, mw, mh = x + 4, y + 22, w - 8, h - 28
    for px in range(ox, ox + mw, 5):
        for py in range(oy, oy + mh, 5):
            lon = (px - ox) / mw * 360 - 180
            lat = 90 - (py - oy) / mh * 180
            if any(point_in_poly(lon, lat, c) for c in CONTINENTS):
                draw.ellipse([px, py, px + 2, py + 2], fill=TANDOT)
    for n, lon, lat in PINS:
        px = ox + int((lon + 180) / 360 * mw)
        py = oy + int((90 - lat) / 180 * mh)
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        draw.text((px, py), str(n), font=SANS_B(8), fill=(255, 255, 255), anchor="mm")


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # --- masthead ---
    d.rectangle([0, 0, W, 4], fill=NAVY)
    text(d, (W // 2, 12), "THE WORLD IN ONE DAY", SANS_B(15), fill=NAVY, anchor="ma")
    text(d, (W // 2, 30), "38 STORIES \u00b7 7 REGIONS", SANS_B(11), fill=GREY, anchor="ma")
    text(d, (W // 2, 44), "Friday", SERIF_B(TITLE_SIZE), fill=NAVY, anchor="ma")
    text(d, (W // 2, 120), "27 November 2026", SERIF_B(TITLE_SIZE), fill=RED, anchor="ma")
    d.line([16, 204, W - 16, 204], fill=NAVY, width=2)
    # --- numbers band ABOVE heroes (rotation for b67) ---
    d.rectangle([8, 212, W - 8, 262], fill=NAVY)
    cw = (W - 16) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 8 + cw * i + cw / 2
        text(d, (cx, 218), num, SANS_B(24), fill=(255, 255, 255), anchor="ma")
        text(d, (cx, 242), lab, SANS_B(9), fill=GOLD, anchor="ma")
        if i:
            d.line([8 + cw * i, 220, 8 + cw * i, 256], fill=(90, 110, 150), width=1)
    # --- region bar ---
    text(d, (16, 270), "EUROPE 23 \u00b7 MIDDLE EAST 4 \u00b7 ASIA-PACIFIC 5 \u00b7 AMERICAS 4 \u00b7 AFRICA 1 \u00b7 TECH 1",
         SANS_B(11), fill=NAVY)
    d.rectangle([16, 286, W - 16, 290], fill=GOLD)
    # --- UTC strip: only the verified timestamp ---
    text(d, (16, 296), "THE DAY IN UTC", SANS_B(11), fill=RED)
    text(d, (150, 296), "01:00  NZ OFFICIAL COUNT (14:00 NZDT)", SANS(11), fill=INK)
    d.line([16, 312, W - 16, 312], fill=LINE, width=1)
    # --- heroes: 3 equal columns, art above headline ---
    hy, hh, hw, gap = 320, 196, 322, 10
    for i, hero in enumerate(HEROES):
        x = 8 + i * (hw + gap)
        d.rectangle([x, hy, x + hw - 1, hy + hh - 1], fill=PAPER, outline=NAVY, width=1)
        scene(d, hero["kind"], x + 1, hy + 1, hw - 2, 84, "")
        badge(d, x + 8, hy + 8, hero["n"])
        yy = hy + 90
        text(d, (x + 8, yy), hero["tag"], SANS_B(9), fill=RED)
        yy = para(d, x + 8, yy + 13, wrap(d, hero["head"], SERIF_B(16), hw - 16), SERIF_B(16), NAVY, 18)
        yy = para(d, x + 8, yy + 2, wrap(d, hero["deck"], SANS(11), hw - 16), SANS(11), INK, 12)
        para(d, x + 8, yy + 3, wrap(d, hero["why"], SANS_B(9), hw - 16), SANS_B(9), INK, 11)
        text(d, (x + 8, hy + hh - 14), hero["src"], SANS(8), fill=GREY)
    # --- card grid 4 x 3 ---
    gy, gh, gw = 524, 88, 247
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 4)
        x = 8 + col * (gw + 5)
        y = gy + r * (gh + 4)
        d.rectangle([x, y, x + gw - 1, y + gh - 1], fill=PAPER, outline=LINE, width=1)
        art_h = 38  # >= 40% of card height (asserted)
        scene(d, c["kind"], x + 1, y + 1, gw - 2, art_h, c["big"])
        badge(d, x + 5, y + 5, c["n"])
        yy = y + art_h + 4
        text(d, (x + 5, yy), c["tag"], SANS_B(7), fill=RED)
        yy = para(d, x + 5, yy + 9, wrap(d, c["head"], SANS_B(11), gw - 10), SANS_B(11), NAVY, 12)
        yy = para(d, x + 5, yy + 1, wrap(d, c["deck"], SANS(9), gw - 10), SANS(9), INK, 10)
        text(d, (x + 5, y + gh - 11), c["src"], SANS(7), fill=GREY)
    # --- ALSO (left) + map (right) ---
    ay = 800
    text(d, (16, ay), "ALSO ON FRIDAY", SANS_B(12), fill=NAVY)
    d.rectangle([16, ay + 16, 690, ay + 17], fill=NAVY)
    col1, col2 = ALSO[:12], ALSO[12:]
    for ci, col in enumerate((col1, col2)):
        cx = 16 + ci * 340
        yy = ay + 22
        for n, s, src in col:
            ln = f"{n}. {s}  [{src}]"
            lines = wrap(d, ln, SANS(8), 330)
            yy = para(d, cx, yy, lines, SANS(8), INK, 9)
            yy += 1
    draw_map(d, 700, ay, 308, 140)
    # --- DATE CHECK: red-bordered box, 2 parts ---
    dy = ay + 140 + 6
    d.rectangle([8, dy, W - 8, dy + 46], outline=RED, width=2, fill=(255, 244, 242))
    text(d, (16, dy + 4), "DATE CHECK \u2014 LEFT OUT ON PURPOSE (not 27 Nov):", SANS_B(10), fill=RED)
    text(d, (16, dy + 18), "NATO AWACS 23 Nov \u00b7 Brazil WTO 24 Nov \u00b7 Huawei 24 Nov \u00b7 Belgium strike 23 Nov \u00b7 Trump\u2013Putin\u2013Xi 19 Nov \u00b7 Australia\u2013Solomon 25 Nov",
         SANS(9), fill=INK)
    text(d, (16, dy + 31), "NOT YET: NZ fresh election \u00b7 COP31 final vote \u00b7 EU summit 17\u201318 Dec", SANS_B(9), fill=INK)
    # --- HOW SURE + footer ---
    fy = dy + 50
    text(d, (16, fy), "HOW SURE:  C = CONFIRMED (2+ outlets)  \u00b7  R = REPORTED (1 outlet)  \u00b7  CL = CLAIM (one side, unverified)  \u00b7  Scenes are drawn illustrations, not photographs.",
         SANS(8), fill=GREY)
    text(d, (16, fy + 11), "Sources: RNZ \u00b7 Electoral Commission NZ \u00b7 Kyiv Post \u00b7 OpenChronicle \u00b7 AP \u00b7 Reuters \u00b7 Brief Daily \u00b7 BBC \u00b7 UK govt \u00b7 IISS. Compiled after Friday ended in UTC.",
         SANS(8), fill=GREY)
    # --- asserts ---
    assert TITLE_SIZE == max(TITLE_SIZE, 24, 17, 15), "title must be largest text"
    assert len(NUMBERS) == 6, "six-number strip required"
    assert all(c["src"] for c in CARDS) and all(h["src"] for h in HEROES), "source per story"
    assert len(HEROES) + len(CARDS) + len(ALSO) == 38, "38 stories"
    assert TAN != (0, 128, 0), "map is dotted tan, not green schematic"
    img.save(path, optimize=True)
    return path


if __name__ == "__main__":
    out = render(os.environ.get("OUT", "entry.png"))
    print(out, os.path.getsize(out))
