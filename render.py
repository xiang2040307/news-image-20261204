#!/usr/bin/env python3
"""One-day news poster for Friday 4 December 2026.

Draws a 1024x1024 PNG: a masthead naming the day, six story cards
(two columns, three rows) and an "Also today" strip at the bottom.
The six stories were verified on 4 Dec 2026 against the 8to5 morning
briefing and the Stockbiz / Saachi Baat / iqmia / Nexus Europa
roundups of the same day.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
BG = (12, 26, 51)
PAPER = (255, 255, 255)
TEXT = (15, 23, 42)
MUTED = (88, 98, 116)
ACCENT = (214, 178, 58)
PANEL = (23, 43, 77)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


TITLE_FONT = load("DejaVuSans-Bold.ttf", 60)
DATE_FONT = load("DejaVuSans-Bold.ttf", 32)
SIDE_FONT = load("DejaVuSans-Bold.ttf", 22)
LABEL_FONT = load("DejaVuSans-Bold.ttf", 20)
HEAD_FONT = load("DejaVuSans-Bold.ttf", 26)
BODY_FONT = load("DejaVuSans.ttf", 20)
SMALL_FONT = load("DejaVuSans.ttf", 19)

# tag, accent colour, headline, two-to-three-line summary
STORIES = [
    {
        "tag": "VENEZUELA",
        "color": (24, 80, 146),
        "head": "Exiled leader comes home",
        "body": "Edmundo Gonzalez returns after two years in exile; "
                "crowds chant \"elections now\".",
    },
    {
        "tag": "SERBIA",
        "color": (120, 72, 20),
        "head": "Ruling party quits the race",
        "body": "Vucic's party boycotts the 27 December vote, leaving "
                "student candidate Saicic favourite.",
    },
    {
        "tag": "UKRAINE",
        "color": (146, 32, 32),
        "head": "Drone sinks Russian warship",
        "body": "Ukraine says sea drones sank the corvette Mercury and "
                "damaged a cargo ship off Benghazi, Libya.",
    },
    {
        "tag": "GERMANY",
        "color": (28, 112, 92),
        "head": "Berlin summons Moscow's envoy",
        "body": "Germany summons Russia's ambassador after a drone "
                "strike damaged its Kyiv embassy; more missiles "
                "pledged.",
    },
    {
        "tag": "GAZA",
        "color": (96, 58, 140),
        "head": "500 troops bound for Gaza",
        "body": "About 500 international troops are to deploy to Gaza "
                "within two months as a stabilisation force.",
    },
    {
        "tag": "MARKETS",
        "color": (150, 96, 10),
        "head": "Bitcoin's worst day in years",
        "body": "Bitcoin suffers its sharpest daily sell-off in four "
                "years, while gold hits $3,756 an ounce.",
    },
]

ALSO_TODAY = (
    "Also today:  Trump signs permitting overhaul, revives Keystone XL  "
    "\u00b7  Mexico arrests 13 officials  \u00b7  "
    "UAE quits the Sudan Quad  \u00b7  Bolton faces sentencing  \u00b7  "
    "Record El Ni\u00f1o to peak soon  \u00b7  "
    "Gaia maps the Milky Way"
)


def fit_lines(text, width, limit):
    """Wrap text to at most `limit` lines of about `width` chars."""
    return textwrap.wrap(text, width=width)[:limit]


def draw_card(draw, x, y, w, h, story):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=16, fill=PAPER)
    draw.rectangle([x, y, x + 10, y + h], fill=story["color"])
    draw.text((x + 28, y + 16), story["tag"], font=LABEL_FONT,
              fill=story["color"])
    cursor = y + 46
    for line in fit_lines(story["head"], 24, 2):
        draw.text((x + 28, cursor), line, font=HEAD_FONT, fill=TEXT)
        cursor += 33
    cursor += 8
    for line in fit_lines(story["body"], 36, 3):
        draw.text((x + 28, cursor), line, font=BODY_FONT, fill=MUTED)
        cursor += 26


canvas = Image.new("RGB", (PAGE, PAGE), BG)
pen = ImageDraw.Draw(canvas)

# ---- masthead ----
pen.text((36, 26), "WORLD NEWS", font=TITLE_FONT, fill=(255, 255, 255))
pen.text((36, 100), "FRIDAY  \u00b7  4 DECEMBER 2026", font=DATE_FONT,
         fill=ACCENT)
pen.text((PAGE - 36, 44), "ONE DAY", font=SIDE_FONT,
         fill=(255, 255, 255), anchor="ra")
pen.text((PAGE - 36, 76), "IN THE WORLD", font=SIDE_FONT,
         fill=(255, 255, 255), anchor="ra")
pen.text((PAGE - 36, 108), "6 STORIES", font=SIDE_FONT, fill=ACCENT,
         anchor="ra")
pen.rectangle([0, 148, PAGE, 154], fill=ACCENT)

# ---- six story cards ----
MARGIN, TOP = 28, 176
CARD_W, CARD_H, GAP = 474, 210, 18
for index, story in enumerate(STORIES):
    col, row = index % 2, index // 2
    cx = MARGIN + col * (CARD_W + GAP)
    cy = TOP + row * (CARD_H + GAP)
    draw_card(pen, cx, cy, CARD_W, CARD_H, story)

# ---- also-today strip ----
strip_y = TOP + 3 * CARD_H + 2 * GAP + 14
pen.rounded_rectangle([MARGIN, strip_y, PAGE - MARGIN, strip_y + 118],
                      radius=12, fill=PANEL)
pen.text((MARGIN + 24, strip_y + 12), "ALSO TODAY", font=LABEL_FONT,
         fill=ACCENT)
cursor = strip_y + 42
for line in fit_lines(ALSO_TODAY, 82, 3):
    pen.text((MARGIN + 24, cursor), line, font=SMALL_FONT,
             fill=(226, 232, 240))
    cursor += 24

# ---- footer ----
pen.text((36, PAGE - 34),
         "make.fun  \u00b7  One image, one day of world news.",
         font=SMALL_FONT, fill=(148, 163, 184))
pen.text((PAGE - 36, PAGE - 34), "4 DEC 2026", font=SMALL_FONT,
         fill=(148, 163, 184), anchor="ra")

canvas.save("entry.png", optimize=True)
print("wrote entry.png", canvas.size)
