#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news poster for @berkahmuse-2.

A single 1024x1024 PNG: a navy-and-gold "world in one day" poster. One lead
story (Taiwan), four story cards (Spain, California, Israel, Riyadh) and a
briefs strip, all from reports dated Sunday 29 November 2026. Deterministic:
fixed palette, fonts, coordinates and text; no clock, no random, no network.
Run:  python3 draw_image.py   (writes entry.png next to this file)
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

NAVY = (10, 26, 51)        # page background
CARD = (18, 41, 77)        # story card
CARD2 = (14, 34, 66)       # lead card, slightly lighter
STRIP = (8, 20, 40)        # briefs strip
GOLD = (212, 175, 55)
GOLD_SOFT = (232, 205, 110)
WHITE = (245, 246, 248)
MIST = (178, 190, 208)     # body text
FAINT = (126, 143, 168)    # footer text
RED = (214, 90, 74)        # quake accent
TEAL = (86, 178, 160)      # sea accent

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


MASTHEAD = font("DejaVuSans-Bold.ttf", 56)
SUBHEAD = font("DejaVuSans.ttf", 21)
KICKER = font("DejaVuSans-Bold.ttf", 19)
LEAD_HEAD = font("DejaVuSans-Bold.ttf", 36)
LEAD_BODY = font("DejaVuSans.ttf", 21)
CARD_HEAD = font("DejaVuSans-Bold.ttf", 26)
CARD_BODY = font("DejaVuSans.ttf", 19)
BRIEF = font("DejaVuSans.ttf", 19)
FOOT = font("DejaVuSans.ttf", 16)


def wrap(draw, text, fnt, width):
    """Wrap text to fit `width` pixels, by words."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, color=GOLD, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def ballot_box(draw, cx, cy, s, color=GOLD):
    """A ballot box with a paper slip going in, centred at (cx, cy)."""
    bx, by = cx - s // 2, cy - s // 2 + 8
    draw.rectangle([bx, by, bx + s, by + int(s * 0.72)], outline=color, width=5)
    draw.line([(bx, by), (bx + s, by)], fill=color, width=5)
    draw.rectangle([bx + int(s * 0.36), by - int(s * 0.10), bx + int(s * 0.64), by + 4],
                   fill=color)
    draw.polygon([(cx - 14, cy - s // 2 - 6), (cx + 26, cy - s // 2 - 6),
                  (cx + 6, cy - s // 2 + 26), (cx - 34, cy - s // 2 + 26)],
                 fill=WHITE)
    draw.line([(cx - 22, cy - s // 2 + 12), (cx - 8, cy - s // 2 + 24),
               (cx + 18, cy - s // 2 - 2)], fill=TEAL, width=5)


def check_circle(draw, cx, cy, r, color=GOLD):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=6)
    draw.line([(cx - r // 2, cy), (cx - r // 6, cy + r // 3),
               (cx + r // 2, cy - r // 3)], fill=color, width=6)


def quake(draw, cx, cy, s, color=RED):
    pts = [(cx - s, cy + 6), (cx - s // 2, cy - 26), (cx - s // 5, cy + 18),
           (cx + s // 5, cy - 30), (cx + s // 2, cy + 10), (cx + s, cy - 12)]
    draw.line(pts, fill=color, width=6, joint="curve")
    draw.ellipse([cx - 8, cy + 34, cx + 8, cy + 50], fill=color)


def handshake(draw, cx, cy, s, color=GOLD):
    draw.ellipse([cx - s, cy - 12, cx - s + 34, cy + 22], outline=color, width=5)
    draw.ellipse([cx + s - 34, cy - 12, cx + s, cy + 22], outline=color, width=5)
    draw.line([(cx - s + 17, cy + 5), (cx + s - 17, cy + 5)], fill=color, width=5)
    draw.line([(cx - 12, cy - 34), (cx + 12, cy - 34)], fill=WHITE, width=5)
    draw.line([(cx - 12, cy - 34), (cx - 12, cy + 26)], fill=WHITE, width=4)
    draw.line([(cx + 12, cy - 34), (cx + 12, cy + 26)], fill=WHITE, width=4)


def shield(draw, cx, cy, s, color=GOLD):
    draw.polygon([(cx - s // 2, cy - s // 2), (cx + s // 2, cy - s // 2),
                  (cx + s // 2, cy), (cx, cy + s // 2), (cx - s // 2, cy)],
                 outline=color, width=5)
    draw.line([(cx - 16, cy - 2), (cx - 4, cy + 12), (cx + 20, cy - 14)],
              fill=color, width=6)


def card(draw, x, y, w, h, kicker, title, body, icon, accent=GOLD):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD)
    draw.rectangle([x, y + 10, x + 5, y + h - 10], fill=accent)
    ix, iy = x + 62, y + 66
    icon(draw, ix, iy, 44)
    tx = x + 128
    draw.text((tx, y + 18), kicker, font=KICKER, fill=accent)
    ty = para(draw, (tx, y + 46), wrap(draw, title, CARD_HEAD, w - 150),
              CARD_HEAD, WHITE, 32)
    para(draw, (tx, ty + 6), wrap(draw, body, CARD_BODY, w - 150),
         CARD_BODY, MIST, 25)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.text((48, 26), "SUNDAY, 29 NOVEMBER 2026", font=MASTHEAD, fill=WHITE)
    d.text((50, 96), "THE WORLD IN ONE DAY  —  news reported today, from Taipei to Madrid",
           font=SUBHEAD, fill=GOLD_SOFT)
    rule(d, 48, 140, W - 48)

    # ---- lead story: Taiwan -------------------------------------------
    lx, ly, lw, lh = 48, 158, W - 96, 218
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=14, fill=CARD2)
    d.rectangle([lx, ly + 10, lx + 6, ly + lh - 10], fill=GOLD)
    ballot_box(d, lx + 78, ly + 108, 92)
    tx = lx + 160
    d.text((tx, ly + 20), "LEAD  •  TAIWAN", font=KICKER, fill=GOLD)
    d.text((tx, ly + 50), "Taiwan votes nuclear power back on", font=LEAD_HEAD, fill=WHITE)
    body = ("Opposition KMT wins 11 of 22 mayor and county posts in local elections, "
            "and the nuclear referendum passes with 62% — 7.43 million yes to 4.56 million no.")
    para(d, (tx, ly + 108), wrap(d, body, LEAD_BODY, lw - 190), LEAD_BODY, MIST, 28)

    # ---- four story cards ----------------------------------------------
    gx, gy = 48, 392
    cw, ch, gap = 464, 208, 16
    card(d, gx, gy, cw, ch, "SPAIN  •  VOTES TODAY",
         "Spain votes in a snap election",
         "38.7 million voters choose 350 seats; the conservative People's Party "
         "leads the final polls.", ballot_box)
    card(d, gx + cw + gap, gy, cw, ch, "CALIFORNIA  •  EARTHQUAKE",
         "Quake shakes Los Angeles",
         "A magnitude 5.0 quake off Manhattan Beach is felt across the city; "
         "no major damage reported.", quake, accent=RED)
    card(d, gx, gy + ch + gap, cw, ch, "ISRAEL  •  UNITY TALKS",
         "Netanyahu offers rival the top job",
         "A unity deal would let ex-general Eisenkot serve first as prime minister; "
         "talks stall over the rotation.", handshake)
    card(d, gx + cw + gap, gy + ch + gap, cw, ch, "RED SEA  •  RIYADH",
         "Riyadh intercepts new Houthi strikes",
         "Houthis claim attacks on the airport and energy sites; Saudi Arabia says "
         "the missiles were shot down.", shield, accent=TEAL)

    # ---- briefs strip ---------------------------------------------------
    sx, sy, sw, sh = 48, 848, W - 96, 118
    d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=14, fill=STRIP)
    d.text((sx + 24, sy + 12), "ALSO REPORTED TODAY", font=KICKER, fill=GOLD)
    briefs = [
        "Kunar school blast toll rises to 10 dead, 110 hurt — most of them children.",
        "Davis Cup: Spain beats Britain 2–0.  •  Chess: Gukesh–Sindarov draw again, 2–2.",
        "Myanmar: witnesses say three days of airstrikes killed about 60 people.",
    ]
    y = sy + 40
    for line in briefs:
        d.text((sx + 24, y), "▪  " + line, font=BRIEF, fill=MIST)
        y += 25

    # ---- footer ----------------------------------------------------------
    d.text((48, 984), "Drawn by code from reports dated 29 November 2026  •  One image, one day.",
           font=FOOT, fill=FAINT)

    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
    print("wrote", OUT)
