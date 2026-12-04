#!/usr/bin/env python3
"""news-image-20261204 v2 — draw THE WORLD TODAY front page, 1024x1024.

Fresh build from zero. Pillow only, deterministic: no network, no clock,
no randomness. Running it twice produces byte-identical entry.png.
24 stories, all first reported Friday 4 December 2026.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 242, 227)
INK = (26, 26, 26)
RED = (176, 30, 30)
DARKRED = (155, 28, 28)
PANEL = (239, 232, 213)
GOLD = (232, 169, 12)
TEAL = (15, 118, 110)
BLUE = (31, 78, 121)
AMBER = (138, 109, 0)
GRAY = (90, 90, 90)
LINE = (200, 192, 172)
BLACKBAR = (18, 18, 18)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 46)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_SMALL = font("DejaVuSans.ttf", 10)
F_SMALLB = font("DejaVuSans-Bold.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 10)
F_HEAD = font("DejaVuSans-Bold.ttf", 15)
F_CAP = font("DejaVuSans.ttf", 11)
F_NUM = font("DejaVuSans-Bold.ttf", 25)
F_NUML = font("DejaVuSans.ttf", 10)
F_GTAG = font("DejaVuSans-Bold.ttf", 9)
F_GHEAD = font("DejaVuSans-Bold.ttf", 12)
F_GCAP = font("DejaVuSans.ttf", 10)
F_ATITLE = font("DejaVuSans-Bold.ttf", 12)
F_AITEM = font("DejaVuSans.ttf", 10)
F_ABOLD = font("DejaVuSans-Bold.ttf", 10)
F_NTITLE = font("DejaVuSans-Bold.ttf", 11)
F_NITEM = font("DejaVuSans.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 10)
F_CIRC = font("DejaVuSans-Bold.ttf", 11)
F_CHIP = font("DejaVuSans-Bold.ttf", 9)


def wrap(text, fnt, width, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tag_color(tag):
    if tag.startswith("EUROPE"):
        return BLUE
    if tag.startswith("ASIA"):
        return DARKRED
    if tag.startswith("MIDDLE EAST"):
        return AMBER
    if tag.startswith("OCEANIA") or tag.startswith("AFRICA"):
        return TEAL
    if tag.startswith("N. AMERICA"):
        return BLUE
    return (85, 85, 85)


def chip_color(label):
    if label == "OFFICIAL":
        return BLUE
    if label == "CLAIM":
        return AMBER
    return DARKRED


def draw_chip(d, x, y, label):
    w = int(d.textlength(label, font=F_CHIP)) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=chip_color(label))
    d.text((x + 5, y + 2), label, font=F_CHIP, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- icons
# Each icon draws inside the square (x, y, s). Simple flat pictograms.

def ic_kyiv(d, x, y, s):
    u = s / 48.0
    d.rectangle([x + 10 * u, y + 16 * u, x + 38 * u, y + 44 * u], fill=(120, 120, 120))
    d.rectangle([x + 14 * u, y + 20 * u, x + 20 * u, y + 26 * u], fill=(247, 242, 227))
    d.rectangle([x + 28 * u, y + 20 * u, x + 34 * u, y + 26 * u], fill=(247, 242, 227))
    d.rectangle([x + 14 * u, y + 32 * u, x + 20 * u, y + 38 * u], fill=(247, 242, 227))
    d.rectangle([x + 28 * u, y + 32 * u, x + 34 * u, y + 38 * u], fill=(247, 242, 227))
    d.polygon([(x + 24 * u, y + 2 * u), (x + 30 * u, y + 12 * u),
               (x + 27 * u, y + 10 * u), (x + 28 * u, y + 16 * u),
               (x + 20 * u, y + 16 * u), (x + 21 * u, y + 10 * u),
               (x + 18 * u, y + 12 * u)], fill=(232, 120, 12))


def ic_verdict(d, x, y, s):
    u = s / 48.0
    d.rectangle([x + 10 * u, y + 6 * u, x + 38 * u, y + 42 * u], fill=(255, 255, 255),
                outline=(26, 26, 26), width=max(1, int(u)))
    for yy in (14, 21, 28):
        d.rectangle([x + 14 * u, y + yy * u, x + 34 * u, y + (yy + 2) * u], fill=(120, 120, 120))
    d.ellipse([x + 26 * u, y + 28 * u, x + 42 * u, y + 44 * u], outline=DARKRED,
              width=max(2, int(2 * u)))
    d.line([x + 30 * u, y + 36 * u, x + 33 * u, y + 40 * u, x + 39 * u, y + 32 * u],
           fill=DARKRED, width=max(2, int(2 * u)))


def ic_missile(d, x, y, s):
    u = s / 48.0
    d.polygon([(x + 34 * u, y + 6 * u), (x + 40 * u, y + 12 * u),
               (x + 20 * u, y + 32 * u), (x + 14 * u, y + 26 * u)], fill=(120, 120, 120))
    d.polygon([(x + 34 * u, y + 6 * u), (x + 40 * u, y + 12 * u),
               (x + 36 * u, y + 14 * u), (x + 30 * u, y + 8 * u)], fill=DARKRED)
    d.polygon([(x + 20 * u, y + 32 * u), (x + 14 * u, y + 26 * u),
               (x + 8 * u, y + 30 * u), (x + 14 * u, y + 36 * u)], fill=(90, 90, 90))
    d.polygon([(x + 14 * u, y + 36 * u), (x + 8 * u, y + 42 * u),
               (x + 4 * u, y + 38 * u), (x + 10 * u, y + 32 * u)], fill=(232, 120, 12))
    d.arc([x + 2 * u, y + 26 * u, x + 30 * u, y + 46 * u], start=200, end=340,
          fill=TEAL, width=max(2, int(2 * u)))


def ic_train(d, x, y, s):
    u = s / 48.0
    d.rectangle([x + 6 * u, y + 10 * u, x + 42 * u, y + 32 * u], fill=(31, 78, 121))
    for i in range(3):
        d.rectangle([x + (10 + i * 11) * u, y + 15 * u, x + (17 + i * 11) * u,
                     y + 23 * u], fill=(180, 220, 240))
    d.rectangle([x + 6 * u, y + 32 * u, x + 42 * u, y + 35 * u], fill=(26, 26, 26))
    for cx in (14, 24, 34):
        d.ellipse([x + (cx - 3) * u, y + 35 * u, x + (cx + 3) * u, y + 41 * u],
                  fill=(26, 26, 26))


def ic_picket(d, x, y, s):
    import math
    u = s / 48.0
    d.rectangle([x + 22 * u, y + 26 * u, x + 26 * u, y + 46 * u], fill=(120, 90, 40))
    pts = []
    cx, cy, r = 24 * u, 16 * u, 13 * u
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4
        pts.append((x + cx + r * math.cos(a), y + cy + r * math.sin(a)))
    d.polygon(pts, fill=DARKRED)
    d.text((x + 17 * u, y + 11 * u), "STOP", font=font("DejaVuSans-Bold.ttf", max(6, int(8 * u))),
           fill=(255, 255, 255))


def ic_bars(d, x, y, s):
    u = s / 48.0
    for i in range(4):
        bx = x + (8 + i * 9) * u
        d.rectangle([bx, y + 6 * u, bx + 5 * u, y + 42 * u], fill=(120, 120, 120))
    d.rectangle([x + 4 * u, y + 42 * u, x + 44 * u, y + 45 * u], fill=(26, 26, 26))


def ic_cart(d, x, y, s):
    u = s / 48.0
    d.polygon([(x + 8 * u, y + 12 * u), (x + 40 * u, y + 12 * u),
               (x + 36 * u, y + 30 * u), (x + 12 * u, y + 30 * u)], fill=TEAL)
    d.line([x + 4 * u, y + 8 * u, x + 10 * u, y + 12 * u], fill=TEAL, width=max(2, int(2 * u)))
    for cx in (16, 32):
        d.ellipse([x + (cx - 3) * u, y + 34 * u, x + (cx + 3) * u, y + 40 * u],
                  fill=(26, 26, 26))
    d.rectangle([x + 30 * u, y + 4 * u, x + 40 * u, y + 12 * u], fill=DARKRED)
    d.text((x + 33 * u, y + 4 * u), "$", font=font("DejaVuSans-Bold.ttf", max(6, int(8 * u))),
           fill=(255, 255, 255))


def ic_ship(d, x, y, s):
    u = s / 48.0
    d.polygon([(x + 6 * u, y + 26 * u), (x + 42 * u, y + 26 * u),
               (x + 36 * u, y + 38 * u), (x + 12 * u, y + 38 * u)], fill=DARKRED)
    d.rectangle([x + 10 * u, y + 16 * u, x + 20 * u, y + 26 * u], fill=(31, 78, 121))
    d.rectangle([x + 22 * u, y + 18 * u, x + 32 * u, y + 26 * u], fill=(232, 169, 12))
    d.rectangle([x + 34 * u, y + 20 * u, x + 40 * u, y + 26 * u], fill=TEAL)
    d.line([x + 4 * u, y + 42 * u, x + 14 * u, y + 42 * u,
            x + 20 * u, y + 44 * u, x + 30 * u, y + 42 * u,
            x + 38 * u, y + 44 * u, x + 44 * u, y + 42 * u],
           fill=(31, 78, 121), width=max(1, int(2 * u)))


def ic_court(d, x, y, s):
    u = s / 48.0
    d.polygon([(x + 24 * u, y + 4 * u), (x + 44 * u, y + 16 * u),
               (x + 4 * u, y + 16 * u)], fill=(120, 90, 40))
    for i in range(3):
        bx = x + (10 + i * 11) * u
        d.rectangle([bx, y + 18 * u, bx + 5 * u, y + 36 * u], fill=(120, 90, 40))
    d.rectangle([x + 6 * u, y + 36 * u, x + 42 * u, y + 40 * u], fill=(120, 90, 40))
    d.rectangle([x + 4 * u, y + 42 * u, x + 44 * u, y + 45 * u], fill=(26, 26, 26))


def ic_tent(d, x, y, s):
    u = s / 48.0
    d.polygon([(x + 24 * u, y + 8 * u), (x + 44 * u, y + 40 * u),
               (x + 4 * u, y + 40 * u)], fill=(180, 140, 80))
    d.polygon([(x + 24 * u, y + 24 * u), (x + 32 * u, y + 40 * u),
               (x + 16 * u, y + 40 * u)], fill=(90, 60, 30))
    d.rectangle([x + 22 * u, y + 4 * u, x + 26 * u, y + 10 * u], fill=(26, 26, 26))
    d.rectangle([x + 26 * u, y + 4 * u, x + 36 * u, y + 10 * u], fill=DARKRED)


def ic_chart(d, x, y, s):
    u = s / 48.0
    vals = [14, 22, 18, 30, 26]
    cols = [TEAL, TEAL, TEAL, DARKRED, TEAL]
    for i, v in enumerate(vals):
        bx = x + (6 + i * 8) * u
        d.rectangle([bx, y + (42 - v) * u, bx + 5 * u, y + 42 * u], fill=cols[i])
    d.line([x + 4 * u, y + 42 * u, x + 44 * u, y + 42 * u], fill=(26, 26, 26),
           width=max(1, int(2 * u)))


def ic_plunge(d, x, y, s):
    u = s / 48.0
    d.line([x + 6 * u, y + 42 * u, x + 44 * u, y + 42 * u], fill=(26, 26, 26),
           width=max(1, int(2 * u)))
    d.line([x + 6 * u, y + 42 * u, x + 6 * u, y + 4 * u], fill=(26, 26, 26),
           width=max(1, int(2 * u)))
    pts = [(6, 30), (14, 22), (22, 12), (30, 16), (38, 34), (44, 40)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        d.line([x + ax * u, y + ay * u, x + bx * u, y + by * u], fill=DARKRED,
               width=max(2, int(2 * u)))
    for ax, ay in pts:
        d.ellipse([x + (ax - 2) * u, y + (ay - 2) * u, x + (ax + 2) * u,
                   y + (ay + 2) * u], fill=DARKRED)


def ic_percent(d, x, y, s):
    u = s / 48.0
    d.ellipse([x + 4 * u, y + 4 * u, x + 44 * u, y + 44 * u], fill=(31, 78, 121))
    d.text((x + 13 * u, y + 10 * u), "%", font=font("DejaVuSans-Bold.ttf", max(10, int(24 * u))),
           fill=(255, 255, 255))


def ic_bitcoin(d, x, y, s):
    u = s / 48.0
    d.ellipse([x + 4 * u, y + 4 * u, x + 44 * u, y + 44 * u], fill=(232, 120, 12))
    d.text((x + 15 * u, y + 9 * u), "B", font=font("DejaVuSans-Bold.ttf", max(10, int(26 * u))),
           fill=(255, 255, 255))


def ic_rocket(d, x, y, s):
    u = s / 48.0
    d.polygon([(x + 24 * u, y + 2 * u), (x + 30 * u, y + 14 * u),
               (x + 30 * u, y + 30 * u), (x + 18 * u, y + 30 * u),
               (x + 18 * u, y + 14 * u)], fill=(240, 240, 240),
              outline=(26, 26, 26))
    d.polygon([(x + 24 * u, y + 2 * u), (x + 30 * u, y + 14 * u),
               (x + 18 * u, y + 14 * u)], fill=DARKRED)
    d.polygon([(x + 18 * u, y + 26 * u), (x + 12 * u, y + 36 * u),
               (x + 18 * u, y + 32 * u)], fill=DARKRED)
    d.polygon([(x + 30 * u, y + 26 * u), (x + 36 * u, y + 36 * u),
               (x + 30 * u, y + 32 * u)], fill=DARKRED)
    d.polygon([(x + 24 * u, y + 30 * u), (x + 28 * u, y + 40 * u),
               (x + 24 * u, y + 46 * u), (x + 20 * u, y + 40 * u)], fill=(232, 169, 12))


def ic_tree(d, x, y, s):
    u = s / 48.0
    d.polygon([(x + 24 * u, y + 4 * u), (x + 36 * u, y + 22 * u),
               (x + 12 * u, y + 22 * u)], fill=TEAL)
    d.polygon([(x + 24 * u, y + 14 * u), (x + 38 * u, y + 32 * u),
               (x + 10 * u, y + 32 * u)], fill=(15, 100, 95))
    d.rectangle([x + 22 * u, y + 32 * u, x + 26 * u, y + 42 * u], fill=(120, 90, 40))
    d.ellipse([x + 4 * u, y + 4 * u, x + 44 * u, y + 44 * u], outline=DARKRED,
              width=max(2, int(3 * u)))
    d.line([x + 10 * u, y + 38 * u, x + 38 * u, y + 10 * u], fill=DARKRED,
           width=max(2, int(3 * u)))


def ic_sun(d, x, y, s):
    import math
    u = s / 48.0
    cx, cy = 24 * u, 22 * u
    for k in range(8):
        a = k * math.pi / 4
        d.line([x + cx + 13 * u * math.cos(a), y + cy + 13 * u * math.sin(a),
                x + cx + 18 * u * math.cos(a), y + cy + 18 * u * math.sin(a)],
               fill=(232, 169, 12), width=max(2, int(2 * u)))
    d.ellipse([x + 13 * u, y + 11 * u, x + 35 * u, y + 33 * u], fill=(232, 169, 12))
    d.rectangle([x + 10 * u, y + 38 * u, x + 38 * u, y + 42 * u], fill=DARKRED)


def ic_phone(d, x, y, s):
    u = s / 48.0
    d.rounded_rectangle([x + 12 * u, y + 4 * u, x + 36 * u, y + 44 * u], radius=3,
                        fill=(26, 26, 26))
    d.rectangle([x + 15 * u, y + 9 * u, x + 33 * u, y + 34 * u], fill=(180, 220, 240))
    d.polygon([(x + 24 * u, y + 12 * u), (x + 31 * u, y + 26 * u),
               (x + 17 * u, y + 26 * u)], fill=DARKRED)
    d.text((x + 22 * u, y + 16 * u), "!", font=font("DejaVuSans-Bold.ttf", max(6, int(10 * u))),
           fill=(255, 255, 255))
    d.rectangle([x + 20 * u, y + 37 * u, x + 28 * u, y + 40 * u], fill=(120, 120, 120))


def ic_boxes(d, x, y, s):
    u = s / 48.0
    d.rectangle([x + 6 * u, y + 26 * u, x + 24 * u, y + 40 * u], fill=(31, 78, 121))
    d.rectangle([x + 26 * u, y + 26 * u, x + 42 * u, y + 40 * u], fill=DARKRED)
    d.rectangle([x + 14 * u, y + 10 * u, x + 34 * u, y + 24 * u], fill=TEAL)
    for bx, by in ((6, 26), (26, 26), (14, 10)):
        for i in range(3):
            d.line([x + (bx + 3 + i * 5) * u, y + (by + 2) * u,
                    x + (bx + 3 + i * 5) * u, y + (by + 12) * u],
                   fill=(255, 255, 255), width=max(1, int(u)))


ICONS = {
    "kyiv": ic_kyiv, "verdict": ic_verdict, "missile": ic_missile,
    "train": ic_train, "picket": ic_picket, "bars": ic_bars,
    "cart": ic_cart, "ship": ic_ship, "court": ic_court,
    "tent": ic_tent, "chart": ic_chart, "plunge": ic_plunge,
    "percent": ic_percent, "bitcoin": ic_bitcoin, "rocket": ic_rocket,
    "tree": ic_tree, "sun": ic_sun, "phone": ic_phone, "boxes": ic_boxes,
}

# ---------------------------------------------------------------- data
TOP3 = [
    ("kyiv", "EUROPE · UKRAINE", "KYIV MOURNS ITS DEAD",
     "Kyiv falls silent for 13 people killed in two days of Russian daytime "
     "strikes. Flags at half-mast; public events banned.", "OFFICIAL"),
    ("verdict", "ASIA · HONG KONG", "CHOI VERDICT: THREE GUILTY",
     "A jury convicts Alex Kwong, his father and brother of murdering "
     "socialite Abby Choi in 2023. The judge calls the killing 'slaughter'.",
     "REPORTED"),
    ("missile", "MIDDLE EAST · SAUDI ARABIA", "MISSILE AT RIYADH STOPPED",
     "The Saudi-led coalition says it intercepted a Houthi cruise missile "
     "headed for Riyadh on Friday morning — the second day running.", "CLAIM"),
]

GRID = [
    (4, "train", "ASIA · KOREA", "KIM COMES HOME",
     "Kim Jong Un crosses home by train at dawn after his first state visit "
     "to China. KCNA hails a 'new higher stage'.", "OFFICIAL"),
    (5, "picket", "EUROPE · ITALY", "ITALY STOPS FOR A DAY",
     "Grassroots unions halt trains, flights and schools for 24 hours. They "
     "demand a 20% pay rise and a €12 minimum wage.", "REPORTED"),
    (6, "bars", "ASIA · SOUTH KOREA", "YOON GETS 23 YEARS",
     "Appeals court cuts the ex-president's jail term to 23 years over drones "
     "flown across the border to North Korea.", "OFFICIAL"),
    (7, "cart", "OCEANIA · AUSTRALIA", "WOOLWORTHS' FAKE DROPS",
     "Court: 'Prices Dropped' tickets misled shoppers on 266 goods. The "
     "chain says a 14m-record database was accessed.", "REPORTED"),
    (8, "ship", "EUROPE · FRANCE", "PARIS HUNTS THE SHADOW FLEET",
     "40 nations meet in Paris to step up boardings of Russia's "
     "sanctions-busting tankers. The EU has blacklisted 670 ships.", "REPORTED"),
    (9, "court", "N. AMERICA · USA", "BOLTON'S DAY IN COURT",
     "Ex-Trump adviser due to be sentenced today for keeping classified "
     "notes. Prosecutors seek five years in prison.", "REPORTED"),
    (10, "tent", "AFRICA · SUDAN", "UN CONDEMNS NYALA STRIKE",
     "UN chief condemns a drone hit on an aid guesthouse in Darfur. UN and "
     "aid staff were inside; no one was hurt.", "OFFICIAL"),
    (11, "chart", "N. AMERICA · USA", "US JOBS DUE TODAY",
     "November payrolls out 8:30am ET: about 90,000 jobs expected, jobless "
     "4.1%. Last read before the Fed meets 9 Dec.", "REPORTED"),
    (12, "plunge", "ASIA · MARKETS", "SEOUL'S WILD RIDE",
     "KOSPI opens 1.83% higher at 5,619, tops 5,680 — then plunges 5.01% to "
     "close at 5,241.55 as foreigners sell 1.35tn won.", "REPORTED"),
    (13, "percent", "ASIA · INDIA", "RBI HIKES TO 6.00%",
     "India's central bank raises its repo rate 50 bps to 6.00% as inflation "
     "tops 6%.", "OFFICIAL"),
    (14, "bitcoin", "MARKETS · CRYPTO", "BITCOIN NEAR 2-YEAR LOW",
     "Bitcoin trades near $51,400 on Friday, close to a two-year low, a day "
     "after a ~13% slide and $2bn of liquidations.", "REPORTED"),
    (15, "rocket", "N. AMERICA · SPACE", "FALCON 9 SET FOR LAUNCH",
     "SpaceX due to launch two Canadian MDA CHORUS radar satellites from "
     "Cape Canaveral at 7:55am ET, booster to land on site.", "REPORTED"),
    (16, "tree", "OCEANIA · AUSTRALIA", "NSW ENDS LOGGING",
     "New South Wales will end native forest logging in state forests by "
     "July 2030, with an $810m transition package.", "OFFICIAL"),
    (17, "sun", "OCEANIA · AUSTRALIA", "SYDNEY SWEATS",
     "Sydney swelters in its first major heatwave of the season; Birdsville "
     "tops 43C as NSW runs 8–12C above average.", "REPORTED"),
    (18, "phone", "OCEANIA · AUSTRALIA", "1 IN 3 FACE ABUSE AT WORK",
     "eSafety's first national survey: one in three workers faced "
     "tech-facilitated abuse in three years; only 15% reported it.", "OFFICIAL"),
    (19, "boxes", "ASIA · SOUTH KOREA", "KOREA MARKS $1TN EXPORTS",
     "President Lee celebrates $1tn in annual exports at Trade Day; Samsung "
     "takes a record $200bn export award.", "OFFICIAL"),
]

ALSO = [
    ("OIL STEADIES NEAR $93", " — Brent ~$93 a barrel on Friday as rising "
     "US supply offsets war fears."),
    ("US BAULKS AT BBC FEE PLAN", " — Washington 'concerned' as Britain "
     "weighs extending the £180 licence fee to streaming viewers; 1.1m sign "
     "a petition."),
    ("STARS' SHOES FOR GAZA KIDS", " — Winslet, Hamilton and Moss donate "
     "signed shoes to a charity auction for children in Gaza and East Africa."),
    ("LECORNU TO SPEAK MONDAY", " — France's PM will address the student "
     "crisis on 7 Dec, his office says Friday."),
    ("CHINA PREVIEWS AIR SHOW", " — Zhuhai show opens Monday: stealth jets "
     "and drones on display."),
    ("BERLIN: KYIV STRIKE A 'PROVOCATION'", " — Germany's defence minister "
     "condemns the drone strike near its Kyiv embassy."),
]

NUMBERS = [
    ("13", "KILLED IN KYIV IN 2 DAYS"),
    ("40", "NATIONS MEET IN PARIS"),
    ("670", "SHIPS ON EU BLACKLIST"),
    ("5,241", "KOSPI CLOSES -5.01%"),
    ("90,000", "US JOBS EXPECTED TODAY"),
]

NOT_TODAY = ("Nvidia chief's Senate hearing — Thu 3 Dec · Trump signs permits "
             "law — Thu 3 Dec · González returns to Venezuela — Thu 3 Dec · "
             "Gaia's 2.8bn-star map — Wed 2 Dec")

SOURCES = ("Sources: Reuters · AP · AFP · Yonhap · KCNA · ABC (AU) · UN · RBI · "
           "The Times · Dimsum Daily · AsiaOne · Spaceflight Now · Morningstar · "
           "Seoul Economic Daily · Korea JoongAng Daily · Medianet · The Aussie "
           "Corporate · BusinessWorld · Sortiraparis · Pollar · The Berlin Eye · "
           "Al Jazeera. Every story "
           "above was first reported Fri 4 Dec 2026; labelled OFFICIAL, REPORTED "
           "or CLAIM.")


def wrap_lead(lead, rest, colw, draw):
    """Wrap an ALSO item: bold lead + regular rest, measured per font."""
    lead_w = draw.textlength(lead, font=F_ABOLD)
    words = rest.split()
    first, i = "", 0
    while i < len(words):
        trial = (first + " " + words[i]).strip()
        if lead_w + 4 + draw.textlength(trial, font=F_AITEM) <= colw or not first:
            first = trial
            i += 1
        else:
            break
    lines = [(lead, first)]
    cur = ""
    while i < len(words):
        trial = (cur + " " + words[i]).strip()
        if draw.textlength(trial, font=F_AITEM) <= colw or not cur:
            cur = trial
            i += 1
        else:
            lines.append(("", cur))
            cur = ""
    if cur:
        lines.append(("", cur))
    return lines[:2]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # red top bar
    d.rectangle([0, 0, W, 8], fill=RED)

    # masthead
    d.text((14, 12), "THE WORLD TODAY", font=F_TITLE, fill=INK)
    d.text((W - 14 - d.textlength("No. 338", font=F_SMALLB), 16), "No. 338",
           font=F_SMALLB, fill=GRAY)
    d.text((W - 14 - d.textlength("PRICE: FREE", font=F_SMALLB), 34), "PRICE: FREE",
           font=F_SMALLB, fill=GRAY)
    d.rectangle([14, 64, W - 14, 66], fill=INK)

    # date line — bigger and more prominent than v1
    d.text((14, 70), "FRIDAY 4 DECEMBER 2026", font=F_DATE, fill=RED)
    right = "ONE DAY · 25 STORIES · ALL FIRST REPORTED TODAY"
    d.text((W - 14 - d.textlength(right, font=F_SMALLB), 80), right,
           font=F_SMALLB, fill=GRAY)
    d.rectangle([14, 104, W - 14, 106], fill=INK)

    # ---- top 3
    top_y, top_h, top_w, gap = 110, 182, 326, 9
    for i, (icon, tag, head, cap, label) in enumerate(TOP3):
        x = 14 + i * (top_w + gap)
        d.rectangle([x, top_y, x + top_w, top_y + top_h], fill=PANEL)
        ICONS[icon](d, x + (top_w - 58) // 2, top_y + 8, 58)
        d.text((x + 10, top_y + 70), tag, font=F_TAG, fill=tag_color(tag))
        hl = wrap(head, F_HEAD, top_w - 20, d)
        yy = top_y + 86
        for ln in hl[:2]:
            d.text((x + 10, yy), ln, font=F_HEAD, fill=INK)
            yy += 18
        cl = wrap(cap, F_CAP, top_w - 20, d)
        yy = top_y + 124
        for ln in cl[:3]:
            d.text((x + 10, yy), ln, font=F_CAP, fill=INK)
            yy += 14
        draw_chip(d, x + 10, top_y + 164, label)

    # ---- numbers strip
    ny, nh = 296, 44
    d.rectangle([14, ny, W - 14, ny + nh], fill=BLACKBAR)
    cw = (W - 28) / 5.0
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 14 + i * cw
        d.text((cx + 10, ny + 3), num, font=F_NUM, fill=GOLD)
        d.text((cx + 10, ny + 30), lab, font=F_NUML, fill=(255, 255, 255))
        if i:
            d.line([cx, ny + 6, cx, ny + nh - 6], fill=(90, 90, 90), width=1)

    # ---- grid 4 x 4
    gx, gy, gw, gh = 14, 344, 246, 106
    for idx, (num, icon, tag, head, cap, label) in enumerate(GRID):
        r, c = divmod(idx, 4)
        x = gx + c * (gw + 3)
        y = gy + r * gh
        if c:
            d.line([x - 2, y + 4, x - 2, y + gh - 6], fill=LINE, width=1)
        if r:
            d.line([x + 4, y - 1, x + gw - 4, y - 1], fill=LINE, width=1)
        cc = TEAL if num % 2 == 0 else RED
        d.ellipse([x + 4, y + 8, x + 26, y + 30], fill=cc)
        num_s = str(num)
        d.text((x + 15 - d.textlength(num_s, font=F_CIRC) / 2, y + 12),
               num_s, font=F_CIRC, fill=(255, 255, 255))
        d.rectangle([x + 30, y + 8, x + 74, y + 52], fill=PANEL)
        ICONS[icon](d, x + 30, y + 8, 44)
        tx = x + 80
        tw = gw - 86
        d.text((tx, y + 8), tag, font=F_GTAG, fill=tag_color(tag))
        hl = wrap(head, F_GHEAD, tw, d)
        yy = y + 21
        for ln in hl[:2]:
            d.text((tx, yy), ln, font=F_GHEAD, fill=INK)
            yy += 13
        # caption spans the full cell width below the icon row
        cl = wrap(cap, F_GCAP, gw - 8, d)
        yy = y + 53
        for ln in cl[:3]:
            d.text((x + 4, yy), ln, font=F_GCAP, fill=INK)
            yy += 12
        draw_chip(d, x + 4, y + 90, label)

    # ---- ALSO TODAY
    ay, ah = 772, 124
    d.rectangle([14, ay, W - 14, ay + ah], outline=INK, width=2)
    d.text((24, ay + 8), "ALSO TODAY", font=F_ATITLE, fill=INK)
    cols = [(24, 478, ALSO[:3]), (512, 478, ALSO[3:])]
    for colx, colw, items in cols:
        yy = ay + 26
        for lead, rest in items:
            lines = wrap_lead(lead, rest, colw, d)
            ly = yy
            for lead_part, rest_part in lines:
                if lead_part:
                    d.text((colx, ly), lead_part, font=F_ABOLD, fill=INK)
                    lw = d.textlength(lead_part, font=F_ABOLD)
                    d.text((colx + lw + 4, ly), rest_part, font=F_AITEM, fill=INK)
                else:
                    d.text((colx, ly), rest_part, font=F_AITEM, fill=INK)
                ly += 13
            yy += 27
    d.text((24, ay + 108),
           "WHERE: Kyiv · Rome · Paris · Beijing · Seoul · Washington · Sydney · "
           "Hong Kong · Riyadh · London",
           font=F_AITEM, fill=GRAY)

    # ---- NOT TODAY strip
    nty, nth = 902, 40
    d.rectangle([14, nty, W - 14, nty + nth], outline=RED, width=2)
    d.text((24, nty + 4), "NOT TODAY — big news, wrong date:", font=F_NTITLE, fill=RED)
    d.text((24, nty + 21), NOT_TODAY, font=F_NITEM, fill=INK)

    # ---- sources footer
    sl = wrap(SOURCES, F_SRC, W - 28, d)
    yy = 948
    for ln in sl[:2]:
        d.text((14, yy), ln, font=F_SRC, fill=INK)
        yy += 13

    # ---- bottom line
    d.text((14, 982), "Drawn by hand — no photographs. Readable at 300 pixels across.",
           font=F_FOOT, fill=GRAY)
    bl = "THE WORLD TODAY · 4 DEC 2026"
    d.text((W - 14 - d.textlength(bl, font=F_FOOT), 982), bl, font=F_FOOT, fill=GRAY)

    img.save(OUT, optimize=True, compress_level=9)


if __name__ == "__main__":
    main()
