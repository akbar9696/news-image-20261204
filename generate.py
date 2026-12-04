#!/usr/bin/env python3
"""Generate entry.png for news-image-20261204.

Deterministic: no network, no clock, no randomness. Pillow + DejaVu only.
Output: entry.png, 1024x1024, a one-page newspaper "THE WORLD TODAY"
summing up Friday 4 December 2026. Every story was first reported on
4 December 2026 (verified against at least two sources each).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "entry.png")

PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (176, 30, 30)
BLUE = (27, 79, 114)
TEAL = (14, 98, 88)
GOLD = (176, 132, 24)
GREY = (90, 90, 90)
LIGHT = (233, 227, 212)
DARKBAR = (24, 24, 24)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 56)
F_DATE = font("DejaVuSans-Bold.ttf", 25)
F_SUB = font("DejaVuSans.ttf", 15)
F_H1 = font("DejaVuSans-Bold.ttf", 23)
F_C1 = font("DejaVuSans.ttf", 15)
F_TAG = font("DejaVuSans-Bold.ttf", 12)
F_H2 = font("DejaVuSans-Bold.ttf", 18)
F_C2 = font("DejaVuSans.ttf", 13)
F_NUM = font("DejaVuSans-Bold.ttf", 30)
F_NUML = font("DejaVuSans-Bold.ttf", 12)
F_STRIP = font("DejaVuSans-Bold.ttf", 14)
F_STRIPT = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 12)
F_MAST2 = font("DejaVuSans-Bold.ttf", 13)


def wrap(d, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, f, maxw, leading, color=INK):
    lines = wrap(d, text, f, maxw)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=color)
        y += leading
    return y


def tag(d, x, y, label, color):
    w = d.textlength(label, font=F_TAG) + 12
    d.rounded_rectangle([x, y, x + w, y + 18], radius=3, fill=color)
    d.text((x + 6, y + 2), label, font=F_TAG, fill=WHITE)
    return w


# ---------------- pictograms (flat, drawn from scratch) ----------------

def icon_kyiv(d, x, y, s):
    # mourning candle in front of a grey building
    d.rectangle([x, y + s * 0.35, x + s, y + s], fill=(120, 120, 120))
    for r in range(3):
        for c in range(3):
            d.rectangle([x + s * (0.12 + c * 0.3), y + s * (0.45 + r * 0.18),
                         x + s * (0.28 + c * 0.3), y + s * (0.58 + r * 0.18)],
                        fill=(240, 230, 200))
    d.rectangle([x + s * 0.42, y + s * 0.55, x + s * 0.58, y + s * 0.95],
                fill=(245, 240, 225))
    d.ellipse([x + s * 0.40, y + s * 0.18, x + s * 0.60, y + s * 0.42],
              fill=(240, 180, 40))
    d.ellipse([x + s * 0.45, y + s * 0.28, x + s * 0.55, y + s * 0.42],
              fill=(200, 90, 20))


def icon_kim(d, x, y, s):
    # armoured train crossing home
    d.rectangle([x, y + s * 0.30, x + s, y + s * 0.72], fill=(27, 79, 114))
    d.rectangle([x + s * 0.06, y + s * 0.38, x + s * 0.30, y + s * 0.56],
                fill=(200, 225, 240))
    for i in range(3):
        d.rectangle([x + s * (0.36 + i * 0.20), y + s * 0.38,
                     x + s * (0.50 + i * 0.20), y + s * 0.56],
                    fill=(200, 225, 240))
    for i in range(3):
        d.ellipse([x + s * (0.14 + i * 0.30), y + s * 0.70,
                   x + s * (0.30 + i * 0.30), y + s * 0.86], fill=(30, 30, 30))
    d.rectangle([x, y + s * 0.92, x + s, y + s * 0.96], fill=(90, 90, 90))


def icon_italy(d, x, y, s):
    # halted train: red stop bar over a train front
    d.rounded_rectangle([x + s * 0.18, y + s * 0.10, x + s * 0.82, y + s * 0.78],
                        radius=s * 0.08, fill=(60, 60, 60))
    d.rectangle([x + s * 0.28, y + s * 0.20, x + s * 0.72, y + s * 0.42],
                fill=(200, 225, 240))
    d.ellipse([x + s * 0.30, y + s * 0.52, x + s * 0.44, y + s * 0.66],
              fill=(240, 200, 40))
    d.ellipse([x + s * 0.56, y + s * 0.52, x + s * 0.70, y + s * 0.66],
              fill=(240, 200, 40))
    d.rectangle([x, y + s * 0.42, x + s, y + s * 0.58], fill=(176, 30, 30))
    d.text((x + s * 0.30, y + s * 0.44), "STOP", font=font("DejaVuSans-Bold.ttf", int(s * 0.13)),
           fill=WHITE)


def icon_yoon(d, x, y, s):
    # gavel
    d.rectangle([x + s * 0.10, y + s * 0.30, x + s * 0.62, y + s * 0.48],
                fill=(120, 72, 20))
    d.rectangle([x + s * 0.58, y + s * 0.20, x + s * 0.72, y + s * 0.58],
                fill=(90, 50, 10))
    d.rectangle([x + s * 0.30, y + s * 0.48, x + s * 0.42, y + s * 0.92],
                fill=(120, 72, 20))
    d.rectangle([x + s * 0.14, y + s * 0.88, x + s * 0.58, y + s * 0.96],
                fill=(60, 60, 60))


def icon_wool(d, x, y, s):
    # shopping cart with a price tag
    d.polygon([(x + s * 0.10, y + s * 0.15), (x + s * 0.90, y + s * 0.15),
               (x + s * 0.78, y + s * 0.70), (x + s * 0.24, y + s * 0.70)],
              fill=(14, 98, 88))
    d.rectangle([x + s * 0.16, y + s * 0.28, x + s * 0.84, y + s * 0.34],
                fill=(247, 243, 232))
    d.rectangle([x + s * 0.20, y + s * 0.42, x + s * 0.80, y + s * 0.48],
                fill=(247, 243, 232))
    d.ellipse([x + s * 0.28, y + s * 0.76, x + s * 0.40, y + s * 0.88], fill=(30, 30, 30))
    d.ellipse([x + s * 0.62, y + s * 0.76, x + s * 0.74, y + s * 0.88], fill=(30, 30, 30))
    d.polygon([(x + s * 0.62, y + s * 0.05), (x + s * 0.92, y + s * 0.05),
               (x + s * 0.92, y + s * 0.30), (x + s * 0.62, y + s * 0.30)],
              fill=(176, 30, 30))
    d.text((x + s * 0.68, y + s * 0.10), "$", font=font("DejaVuSans-Bold.ttf", int(s * 0.16)),
           fill=WHITE)


def icon_paris(d, x, y, s):
    # tanker at sea
    d.rectangle([x + s * 0.08, y + s * 0.45, x + s * 0.92, y + s * 0.72],
                fill=(176, 30, 30))
    d.rectangle([x + s * 0.16, y + s * 0.18, x + s * 0.34, y + s * 0.45],
                fill=(60, 60, 60))
    d.rectangle([x + s * 0.38, y + s * 0.28, x + s * 0.52, y + s * 0.45],
                fill=(27, 79, 114))
    d.rectangle([x + s * 0.56, y + s * 0.28, x + s * 0.70, y + s * 0.45],
                fill=(176, 132, 24))
    for i in range(3):
        d.arc([x + s * (0.05 + i * 0.32), y + s * 0.78, x + s * (0.35 + i * 0.32),
               y + s * 0.98], 0, 180, fill=(27, 79, 114), width=4)


def icon_bolton(d, x, y, s):
    # courthouse
    d.polygon([(x + s * 0.05, y + s * 0.35), (x + s * 0.50, y + s * 0.05),
               (x + s * 0.95, y + s * 0.35)], fill=(120, 72, 20))
    for i in range(4):
        d.rectangle([x + s * (0.12 + i * 0.22), y + s * 0.38,
                     x + s * (0.24 + i * 0.22), y + s * 0.88], fill=(90, 50, 10))
    d.rectangle([x + s * 0.05, y + s * 0.88, x + s * 0.95, y + s * 0.96],
                fill=(60, 60, 60))


def icon_nyala(d, x, y, s):
    # globe over a house
    d.ellipse([x + s * 0.20, y + s * 0.05, x + s * 0.80, y + s * 0.65],
              fill=(27, 79, 114))
    d.ellipse([x + s * 0.30, y + s * 0.15, x + s * 0.70, y + s * 0.55],
              outline=(200, 225, 240), width=3)
    d.line([x + s * 0.50, y + s * 0.05, x + s * 0.50, y + s * 0.65],
           fill=(200, 225, 240), width=3)
    d.polygon([(x + s * 0.10, y + s * 0.72), (x + s * 0.50, y + s * 0.55),
               (x + s * 0.90, y + s * 0.72)], fill=(176, 30, 30))
    d.rectangle([x + s * 0.18, y + s * 0.72, x + s * 0.82, y + s * 0.95],
                fill=(176, 132, 24))


def icon_jobs(d, x, y, s):
    # bar chart
    heights = [0.30, 0.45, 0.38, 0.60, 0.75]
    for i, hh in enumerate(heights):
        d.rectangle([x + s * (0.06 + i * 0.19), y + s * (0.95 - hh),
                     x + s * (0.20 + i * 0.19), y + s * 0.95],
                    fill=(14, 98, 88) if i < 4 else (176, 30, 30))
    d.line([x, y + s * 0.95, x + s, y + s * 0.95], fill=INK, width=3)


def icon_seoul(d, x, y, s):
    # rising line chart
    pts = [(x + s * 0.05, y + s * 0.80), (x + s * 0.25, y + s * 0.70),
           (x + s * 0.45, y + s * 0.72), (x + s * 0.65, y + s * 0.45),
           (x + s * 0.85, y + s * 0.25)]
    d.line(pts, fill=(14, 98, 88), width=5, joint="curve")
    d.polygon([(x + s * 0.85, y + s * 0.25), (x + s * 0.70, y + s * 0.22),
               (x + s * 0.82, y + s * 0.40)], fill=(14, 98, 88))
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(176, 30, 30))
    d.line([x, y + s * 0.95, x + s, y + s * 0.95], fill=INK, width=3)


ICONS = {"kyiv": icon_kyiv, "kim": icon_kim, "italy": icon_italy,
         "yoon": icon_yoon, "wool": icon_wool, "paris": icon_paris,
         "bolton": icon_bolton, "nyala": icon_nyala, "jobs": icon_jobs,
         "seoul": icon_seoul}

# ---------------- stories: all first reported Friday 4 December 2026 ----------------
TOP3 = [
    dict(icon="kyiv", region="EUROPE · UKRAINE", color=BLUE,
         head="KYIV MOURNS ITS DEAD",
         cap="Kyiv falls silent for 13 people killed in three days of Russian daytime strikes. Flags at half-mast; public events banned.",
         tag="OFFICIAL"),
    dict(icon="kim", region="ASIA · KOREA", color=RED,
         head="KIM COMES HOME",
         cap="Kim Jong Un crosses home by train at dawn after his first state visit to China. KCNA: ties now at a \u201cnew higher stage\u201d.",
         tag="OFFICIAL"),
    dict(icon="italy", region="EUROPE · ITALY", color=TEAL,
         head="ITALY STOPS FOR A DAY",
         cap="Grassroots unions halt trains, flights and schools for 24 hours. They demand a 20% pay rise and a \u20ac12 minimum wage.",
         tag="REPORTED"),
]

GRID = [
    dict(n=4, icon="yoon", region="ASIA · SOUTH KOREA", color=BLUE,
         head="YOON GETS 23 YEARS",
         cap="Appeals court cuts the ex-president\u2019s jail term to 23 years over drones flown across the border to North Korea.",
         tag="OFFICIAL"),
    dict(n=5, icon="wool", region="OCEANIA · AUSTRALIA", color=TEAL,
         head="WOOLWORTHS\u2019 FAKE DROPS",
         cap="Federal Court: \u201cPrices Dropped\u201d tickets misled shoppers on 266 goods. Same day, the chain says a 14m-record customer database was accessed.",
         tag="OFFICIAL"),
    dict(n=6, icon="paris", region="EUROPE · FRANCE", color=RED,
         head="PARIS HUNTS THE SHADOW FLEET",
         cap="40 nations meet in Paris to step up boardings of Russia\u2019s sanctions-busting tankers. The EU has blacklisted about 670 ships.",
         tag="REPORTED"),
    dict(n=7, icon="bolton", region="N. AMERICA · USA", color=BLUE,
         head="BOLTON\u2019S DAY IN COURT",
         cap="Ex-Trump adviser due to be sentenced today for keeping classified notes. Prosecutors seek five years in prison.",
         tag="REPORTED"),
    dict(n=8, icon="nyala", region="AFRICA · SUDAN", color=TEAL,
         head="UN CONDEMNS NYALA STRIKE",
         cap="UN chief condemns a drone hit on an aid guesthouse in Darfur. UN and aid staff were inside; no one was hurt.",
         tag="OFFICIAL"),
    dict(n=9, icon="jobs", region="N. AMERICA · USA", color=RED,
         head="US JOBS DUE TODAY",
         cap="November payrolls out 8:30am ET: about 90,000 jobs expected, jobless 4.1%. Last read before the Fed meets 9 Dec.",
         tag="REPORTED"),
    dict(n=10, icon="seoul", region="ASIA · MARKETS", color=TEAL,
         head="SEOUL SURGES ON CHIPS",
         cap="KOSPI opens 1.83% higher at 5,619 as chip stocks rally. Samsung and SK Hynix lead a seventh straight gain.",
         tag="REPORTED"),
]

NUMBERS = [
    ("13", "KILLED IN KYIV IN 2 DAYS"),
    ("40", "NATIONS MEET IN PARIS"),
    ("670", "SHIPS ON EU BLACKLIST"),
    ("90,000", "US JOBS EXPECTED TODAY"),
]

NOT_TODAY = ("NOT TODAY \u2014 big news, wrong date:  ",
             "Nvidia chief\u2019s Senate hearing \u2014 Thu 3 Dec  \u00b7  "
             "Trump signs permits law \u2014 Thu 3 Dec  \u00b7  "
             "Gonz\u00e1lez returns to Venezuela \u2014 Thu 3 Dec  \u00b7  "
             "Gaia\u2019s 2.8bn-star map \u2014 Wed 2 Dec")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 10], fill=RED)
    d.text((16, 18), "THE WORLD TODAY", font=F_TITLE, fill=INK)
    d.text((16, 84), "No. 338", font=F_MAST2, fill=GREY)
    d.text((W - 16 - d.textlength("PRICE: FREE", font=F_MAST2), 84),
           "PRICE: FREE", font=F_MAST2, fill=GREY)
    d.line([16, 108, W - 16, 108], fill=INK, width=3)
    d.text((16, 116), "FRIDAY 4 DECEMBER 2026", font=F_DATE, fill=RED)
    right = "ONE DAY \u00b7 ELEVEN STORIES \u00b7 ALL FIRST REPORTED TODAY"
    d.text((W - 16 - d.textlength(right, font=F_SUB), 122), right,
           font=F_SUB, fill=GREY)
    d.line([16, 148, W - 16, 148], fill=INK, width=2)

    # ---- top 3 stories ----
    col_w, gap = 320, 16
    for i, s in enumerate(TOP3):
        x = 16 + i * (col_w + gap)
        y = 160
        d.rectangle([x, y, x + col_w, y + 88], fill=LIGHT)
        ICONS[s["icon"]](d, x + col_w // 2 - 40, y + 4, 76)
        d.text((x, y + 96), s["region"], font=F_TAG, fill=s["color"])
        y2 = text_block(d, x, y + 116, s["head"], F_H1, col_w, 26)
        y2 = text_block(d, x, y2 + 4, s["cap"], F_C1, col_w, 19)
        tag(d, x, y2 + 8, s["tag"], s["color"])

    # ---- numbers strip ----
    y = 406
    d.rectangle([16, y, W - 16, y + 52], fill=DARKBAR)
    bw = (W - 32) // 4
    for i, (num, label) in enumerate(NUMBERS):
        x = 16 + i * bw
        d.text((x + 14, y + 6), num, font=F_NUM, fill=(240, 200, 60))
        d.text((x + 14, y + 38), label, font=F_NUML, fill=WHITE)
        if i:
            d.line([x, y + 8, x, y + 44], fill=(90, 90, 90), width=1)

    # ---- grid stories 4-9 ----
    gy = 470
    row_h, col2_w = 92, 488
    for i, s in enumerate(GRID[:6]):
        col = i % 2
        row = i // 2
        x = 16 + col * (col2_w + 16)
        y = gy + row * row_h
        d.ellipse([x, y + 4, x + 30, y + 34], fill=s["color"])
        num = str(s["n"])
        d.text((x + 15 - d.textlength(num, font=F_H2) / 2, y + 8), num,
               font=F_H2, fill=WHITE)
        ix = x + 40
        d.rectangle([ix, y + 4, ix + 72, y + 72], fill=LIGHT)
        ICONS[s["icon"]](d, ix + 6, y + 8, 56)
        tx = ix + 82
        tw = col2_w - 40 - 82
        d.text((tx, y + 2), s["region"], font=F_TAG, fill=s["color"])
        y2 = text_block(d, tx, y + 20, s["head"], F_H2, tw, 22)
        text_block(d, tx, y2 + 2, s["cap"], F_C2, tw, 16)
        d.line([x, y + row_h - 6, x + col2_w, y + row_h - 6], fill=(200, 193, 175), width=1)

    # ---- row 4: story 10 + regions box ----
    y = gy + 3 * row_h
    s = GRID[6]
    x = 16
    d.ellipse([x, y + 4, x + 30, y + 34], fill=s["color"])
    d.text((x + 15 - d.textlength("10", font=F_H2) / 2, y + 8), "10",
           font=F_H2, fill=WHITE)
    ix = x + 40
    d.rectangle([ix, y + 4, ix + 72, y + 72], fill=LIGHT)
    ICONS[s["icon"]](d, ix + 6, y + 8, 56)
    tx = ix + 82
    tw = col2_w - 40 - 82
    d.text((tx, y + 2), s["region"], font=F_TAG, fill=s["color"])
    y2 = text_block(d, tx, y + 20, s["head"], F_H2, tw, 22)
    text_block(d, tx, y2 + 2, s["cap"], F_C2, tw, 16)
    # also-today box (story 11 + where today happened)
    bx = 16 + col2_w + 16
    d.rectangle([bx, y, bx + col2_w, y + 88], outline=INK, width=2)
    d.text((bx + 12, y + 6), "ALSO TODAY", font=F_TAG, fill=RED)
    text_block(d, bx + 12, y + 26,
               "11 \u00b7 NEW DELHI \u2014 RBI hikes its repo rate 50 bps to 6.00% as inflation tops 6%. OFFICIAL",
               F_C2, col2_w - 24, 15)
    text_block(d, bx + 12, y + 56,
               "WHERE: Kyiv \u00b7 Rome \u00b7 Paris \u00b7 Beijing \u00b7 Seoul \u00b7 Washington \u00b7 Sydney \u00b7 Nyala",
               F_C2, col2_w - 24, 15)

    # ---- NOT TODAY strip ----
    y = 846
    d.rectangle([16, y, W - 16, y + 64], fill=(232, 222, 200))
    d.rectangle([16, y, W - 16, y + 64], outline=RED, width=2)
    d.text((28, y + 8), NOT_TODAY[0], font=F_STRIP, fill=RED)
    text_block(d, 28, y + 30, NOT_TODAY[1], F_STRIPT, W - 56, 17)

    # ---- footer ----
    y = 918
    d.line([16, y, W - 16, y], fill=INK, width=2)
    text_block(d, 16, y + 10,
               "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Yonhap \u00b7 KCNA \u00b7 ABC (AU) \u00b7 "
               "UN \u00b7 US Bureau of Labor Statistics \u00b7 Korea Exchange. "
               "Every story above was first reported on Friday 4 December 2026; "
               "claims are labelled OFFICIAL or REPORTED.",
               F_FOOT, W - 32, 16, color=GREY)
    d.text((16, 980),
           "Drawn by hand \u2014 no photographs. Readable at 300 pixels across.",
           font=F_FOOT, fill=GREY)
    d.text((W - 16 - d.textlength("THE WORLD TODAY \u00b7 4 DEC 2026", font=F_FOOT), 980),
           "THE WORLD TODAY \u00b7 4 DEC 2026", font=F_FOOT, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
