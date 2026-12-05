#!/usr/bin/env python3
"""Build-time renderer for the news-image-20261205 entry.

Draws a broadsheet front page ("THE WORLD TODAY") summing up the world
news of Saturday 5 December 2026 and writes entry.png (1024x1024, <1 MiB).
Runs only on the builder's machine; the graded program (main.py) is stdlib
only and copies the committed entry.png to /output/entry.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(BASE, "fonts")
OUT = os.path.join(BASE, "entry.png")

PAPER = (246, 241, 231)
INK = (17, 17, 17)
RED = (176, 42, 32)
NAVY = (28, 47, 74)
NAVY_DARK = (18, 32, 54)
GOLD = (201, 162, 39)
GRAY = (96, 92, 82)
CREAM = (238, 230, 210)
ORANGE = (214, 110, 30)
TEAL = (24, 66, 70)

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, spacing=6):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def rule(draw, y, x0=34, x1=990, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def lead_visual(draw, x, y, w, h):
    """Courthouse + flag scene for the Fort Hood execution lead."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    draw.rectangle([x, y, x + w, y + h], outline=GOLD, width=3)
    # sky stars
    for sx, sy in [(30, 26), (90, 48), (150, 22), (210, 52), (270, 30),
                   (330, 44), (60, 80), (300, 84)]:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                     fill=(220, 220, 200))
    # flag pole + US flag, top right
    px, py = x + w - 118, y + 22
    draw.line([(px, py), (px, py + 108)], fill=CREAM, width=4)
    for i in range(7):
        col = RED if i % 2 == 0 else CREAM
        draw.rectangle([px + 4, py + i * 9, px + 84, py + i * 9 + 9], fill=col)
    draw.rectangle([px + 4, py, px + 38, py + 36], fill=(30, 50, 110))
    for r in range(3):
        for c in range(4):
            draw.ellipse([px + 9 + c * 8, py + 5 + r * 11,
                          px + 12 + c * 8, py + 8 + r * 11], fill=CREAM)
    # courthouse: steps, columns, pediment
    cx, cy, cw = x + 30, y + h - 150, w - 60
    draw.polygon([(cx - 12, cy), (cx + cw + 12, cy),
                  (cx + cw // 2, cy - 52)], fill=CREAM)
    draw.ellipse([cx + cw // 2 - 14, cy - 46, cx + cw // 2 + 14, cy - 18],
                 fill=NAVY)
    draw.rectangle([cx, cy, cx + cw, cy + 10], fill=CREAM)
    for i in range(4):
        colx = cx + 18 + i * ((cw - 36) // 3)
        draw.rectangle([colx, cy + 10, colx + 22, cy + 96], fill=CREAM)
    draw.rectangle([cx - 6, cy + 96, cx + cw + 6, cy + 106], fill=CREAM)
    draw.rectangle([cx - 14, cy + 106, cx + cw + 14, cy + 116], fill=CREAM)
    draw.rectangle([cx - 22, cy + 116, cx + cw + 22, cy + 126], fill=CREAM)
    # caption strip
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=NAVY_DARK)
    draw.text((x + 14, y + h - 28), "FORT HOOD, TEXAS",
              font=font(SANS_B, 17), fill=CREAM)


def mine_visual(draw, x, y, w, h):
    """Reko Diq mine: ochre hills, black mine mouth, warning triangle."""
    draw.rectangle([x, y, x + w, y + h], fill=(138, 109, 59))
    draw.polygon([(x, y + h), (x + w * 0.42, y + 18), (x + w * 0.8, y + h)],
                 fill=(96, 74, 38))
    draw.polygon([(x + w * 0.55, y + h), (x + w, y + 44), (x + w, y + h)],
                 fill=(74, 56, 28))
    draw.rectangle([x + 18, y + h - 66, x + w - 18, y + h], fill=(30, 24, 16))
    draw.pieslice([x + w // 2 - 26, y + h - 58, x + w // 2 + 26, y + h - 6],
                  180, 360, fill=(0, 0, 0))
    draw.polygon([(x + w - 52, y + 12), (x + w - 20, y + 12),
                  (x + w - 36, y + 44)], fill=(232, 190, 40),
                 outline=INK)
    draw.text((x + w - 40, y + 20), "!", font=font(SANS_B, 20), fill=INK)


def kyiv_visual(draw, x, y, w, h):
    """Kyiv under fire: dusk sky, skyline, flame burst."""
    for i in range(h):
        t = i / h
        r = int(214 + (40 - 214) * t)
        g = int(110 + (30 - 110) * t)
        b = int(30 + (70 - 30) * t)
        draw.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    # skyline
    base = y + h
    for bx, bw, bh in [(0, 26, 52), (28, 18, 78), (48, 24, 60),
                       (74, 16, 88), (92, 30, 56), (124, 22, 72)]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(16, 14, 20))
        for wy in range(base - bh + 8, base - 8, 14):
            draw.rectangle([x + bx + 5, wy, x + bx + 9, wy + 6],
                           fill=(240, 200, 90))
    # flame burst over one tower
    fx, fy = x + 82, base - 92
    draw.polygon([(fx - 22, fy + 26), (fx - 6, fy - 8), (fx + 2, fy + 8),
                  (fx + 12, fy - 18), (fx + 24, fy + 26)], fill=(255, 190, 40))
    draw.polygon([(fx - 10, fy + 26), (fx, fy + 2), (fx + 10, fy + 26)],
                 fill=(255, 240, 160))
    # smoke
    for sx, sy, sr in [(118, 26, 10), (128, 14, 13), (104, 12, 8)]:
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(120, 116, 110))


def bitcoin_visual(draw, x, y, w, h):
    """Bitcoin coin: orange disc, white B with two strokes."""
    draw.rectangle([x, y, x + w, y + h], fill=(242, 169, 16))
    cx, cy, r = x + w // 2, y + h // 2, 56
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
                 outline=(255, 255, 255), width=3)
    draw.text((cx - 22, cy - 40), "B", font=font(SANS_B, 72), fill=(255, 255, 255))
    draw.line([(cx - 12, cy - 44), (cx - 12, cy + 44)], fill=(255, 255, 255),
              width=4)
    draw.line([(cx + 12, cy - 44), (cx + 12, cy + 44)], fill=(255, 255, 255),
              width=4)


def sarov_visual(draw, x, y, w, h):
    """Sarov nuclear centre: atom orbits on dark teal, small flame."""
    draw.rectangle([x, y, x + w, y + h], fill=TEAL)
    cx, cy = x + w // 2 - 8, y + h // 2
    for rx, ry in [(52, 18), (18, 52), (40, 40)]:
        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                     outline=(140, 220, 210), width=3)
    draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 210, 80))
    fx, fy = x + w - 34, y + h - 40
    draw.polygon([(fx - 12, fy + 16), (fx - 3, fy - 6), (fx + 3, fy + 6),
                  (fx + 8, fy - 12), (fx + 14, fy + 16)], fill=(255, 170, 30))
    draw.polygon([(fx - 5, fy + 16), (fx + 1, fy + 4), (fx + 7, fy + 16)],
                 fill=(255, 240, 160))


def story_cell(draw, x, y, w, h, visual, kicker, headline, deck):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                   outline=(200, 192, 172), width=1)
    vw, vh = 150, h
    visual(draw, x, y, vw, vh)
    tx = x + vw + 16
    tw = w - vw - 32
    draw.text((tx, y + 10), kicker, font=font(SANS_B, 15), fill=RED)
    hl = wrap(draw, headline, font(SERIF_B, 25), tw)
    yy = draw_lines(draw, hl, tx, y + 32, font(SERIF_B, 25), INK, spacing=2)
    dk = wrap(draw, deck, font(SANS, 16), tw)
    draw_lines(draw, dk, tx, yy + 4, font(SANS, 16), (64, 60, 52), spacing=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 74)
    d.text(((W - d.textlength(title, font=tf)) / 2, 30), title,
           font=tf, fill=INK)
    rule(d, 132, width=3)
    rule(d, 138, width=1)
    d.text((34, 148), "SATURDAY, 5 DECEMBER 2026", font=font(SANS_B, 23),
           fill=INK)
    right = "WORLD NEWS IN ONE IMAGE"
    d.text((990 - d.textlength(right, font=font(SANS_B, 19)), 151), right,
           font=font(SANS_B, 19), fill=GRAY)
    rule(d, 180, width=2)

    # ---- lead story ----
    lx, ly = 34, 196
    lw = 560
    d.text((lx, ly), "LEAD STORY  —  UNITED STATES", font=font(SANS_B, 19),
           fill=RED)
    head = wrap(d, "U.S. ARMY CARRIES OUT FIRST EXECUTION IN 65 YEARS",
                font(SERIF_B, 46), lw)
    yy = draw_lines(d, head, lx, ly + 30, font(SERIF_B, 46), INK, spacing=4)
    stand = wrap(
        d,
        "Fort Hood gunman Nidal Hasan dies by firing squad on Saturday, "
        "hours after the Supreme Court clears the way for the military's "
        "first execution since 1961.",
        font(SANS, 22), lw)
    draw_lines(d, stand, lx, yy + 10, font(SANS, 22), (48, 44, 36), spacing=5)
    lead_visual(d, 618, 196, 372, 344)

    rule(d, 560, width=2)

    # ---- secondary stories, 2 x 2 ----
    gy = 576
    ch, cw = 158, 470
    story_cell(d, 34, gy, cw, ch, mine_visual, "PAKISTAN",
               "HOSTAGES SEIZED AT PAKISTAN MINE",
               "Militants storm Barrick's Reko Diq camp; troops move in to "
               "free them.")
    story_cell(d, 520, gy, cw, ch, kyiv_visual, "UKRAINE",
               "KYIV STRIKES KILL 25",
               "Russian strikes damage the German embassy; Berlin summons "
               "the envoy.")
    story_cell(d, 34, gy + ch + 16, cw, ch, bitcoin_visual, "MARKETS",
               "BITCOIN FALLS BELOW $50,000",
               "Crypto fear hits a record low as encryption-security worries "
               "mount.")
    story_cell(d, 520, gy + ch + 16, cw, ch, sarov_visual, "RUSSIA",
               "FIRE AT SAROV NUCLEAR CENTRE",
               "Five killed at the research site; officials say no radiation "
               "risk.")

    rule(d, 924, width=2)

    # ---- ticker ----
    d.rectangle([34, 936, 990, 984], fill=INK)
    tick = ("ALSO TODAY:  23 migrants die as boat sinks off Tunisia  ·  "
            "India lifts repo rate to 6%  ·  Bolton jailed six months  ·  "
            "Chess: Gukesh–Sindarov draw in Game 9")
    tl = wrap(d, tick, font(SANS_B, 17), 924)
    draw_lines(d, tl, 52, 942, font(SANS_B, 17), (255, 255, 255), spacing=2)

    # ---- footer ----
    foot = "Sources: Reuters, AP, AFP  ·  All events of 5 December 2026"
    d.text(((W - d.textlength(foot, font=font(SANS, 14))) / 2, 994), foot,
           font=font(SANS, 14), fill=GRAY)

    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
