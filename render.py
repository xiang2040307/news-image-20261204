#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news infographic (1024x1024 PNG).

Fresh design for this day only: six verified stories of Friday
4 December 2026 plus an "Also today" strip. Sources checked against
the 8to5 morning briefing, Stockbiz, Saachi Baat, iqmia and Nexus
Europa roundups dated 4 Dec 2026.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (12, 26, 51)
CARD = (255, 255, 255)
INK = (15, 23, 42)
GREY = (88, 98, 116)
GOLD = (214, 178, 58)
STRIP = (23, 43, 77)

FD = "/usr/share/fonts/truetype/dejavu/"


def f(name, size):
    return ImageFont.truetype(FD + name, size)


F_TITLE = f("DejaVuSans-Bold.ttf", 62)
F_DATE = f("DejaVuSans-Bold.ttf", 33)
F_SIDE = f("DejaVuSans-Bold.ttf", 22)
F_TAG = f("DejaVuSans-Bold.ttf", 20)
F_HEAD = f("DejaVuSans-Bold.ttf", 26)
F_BODY = f("DejaVuSans.ttf", 20)
F_FOOT = f("DejaVuSans.ttf", 19)

STORIES = [
    ("VENEZUELA", (24, 80, 146),
     "Exiled leader comes home",
     "Edmundo Gonzalez returns after two years in exile; crowds chant "
     "\"elections now\"."),
    ("SERBIA", (120, 72, 20),
     "Ruling party quits the race",
     "Vucic's party boycotts the 27 December vote, leaving student "
     "candidate Saicic favourite."),
    ("UKRAINE", (146, 32, 32),
     "Drone sinks Russian warship",
     "Ukraine says sea drones sank the corvette Mercury and damaged a "
     "cargo ship off Benghazi, Libya."),
    ("GERMANY", (28, 112, 92),
     "Berlin summons Moscow's envoy",
     "Germany summons Russia's ambassador after a drone strike damaged "
     "its Kyiv embassy and pledges more missiles."),
    ("GAZA", (96, 58, 140),
     "500 troops bound for Gaza",
     "About 500 international troops are to deploy to Gaza within two "
     "months as a stabilisation force."),
    ("MARKETS", (150, 96, 10),
     "Bitcoin's worst day in years",
     "Bitcoin suffers its sharpest daily sell-off in four years, while "
     "gold hits $3,756 an ounce."),
]

ALSO = ("Also today:  Trump signs permitting overhaul, revives Keystone XL  "
        "\u00b7  Mexico arrests 13 officials in anti-cartel sweep  \u00b7  "
        "UAE quits the Sudan Quad  \u00b7  Bolton faces sentencing  \u00b7  "
        "Strongest El Ni\u00f1o on record to peak soon  \u00b7  "
        "Gaia maps the Milky Way")

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.text((36, 24), "WORLD NEWS", font=F_TITLE, fill=(255, 255, 255))
d.text((36, 98), "FRIDAY  \u00b7  4 DECEMBER 2026", font=F_DATE, fill=GOLD)
d.text((W - 36, 42), "ONE DAY", font=F_SIDE, fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 74), "IN THE WORLD", font=F_SIDE, fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 106), "6 STORIES", font=F_SIDE, fill=GOLD, anchor="ra")
d.rectangle([0, 146, W, 152], fill=GOLD)

# ---- story cards: 2 columns x 3 rows ----
GX, GY = 28, 174
CW, CH, GAP = 474, 210, 18
for i, (tag, colour, head, body) in enumerate(STORIES):
    x = GX + (i % 2) * (CW + GAP)
    y = GY + (i // 2) * (CH + GAP)
    d.rounded_rectangle([x, y, x + CW, y + CH], radius=14, fill=CARD)
    d.rectangle([x, y, x + 10, y + CH], fill=colour)
    d.text((x + 28, y + 15), tag, font=F_TAG, fill=colour)
    ty = y + 45
    for ln in textwrap.wrap(head, width=25)[:2]:
        d.text((x + 28, ty), ln, font=F_HEAD, fill=INK)
        ty += 33
    by = ty + 8
    for ln in textwrap.wrap(body, width=37)[:3]:
        d.text((x + 28, by), ln, font=F_BODY, fill=GREY)
        by += 26

# ---- also today strip ----
ay = GY + 3 * CH + 2 * GAP + 14
d.rounded_rectangle([GX, ay, W - GX, ay + 118], radius=12, fill=STRIP)
d.text((GX + 24, ay + 12), "ALSO TODAY", font=F_TAG, fill=GOLD)
by = ay + 42
for ln in textwrap.wrap(ALSO, width=84)[:3]:
    d.text((GX + 24, by), ln, font=F_FOOT, fill=(226, 232, 240))
    by += 24

# ---- footer ----
d.text((36, H - 34), "make.fun  \u00b7  One image, one day of world news.",
       font=F_FOOT, fill=(148, 163, 184))
d.text((W - 36, H - 34), "4 DEC 2026", font=F_FOOT,
       fill=(148, 163, 184), anchor="ra")

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
