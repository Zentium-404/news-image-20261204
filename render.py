"""Draw the WORLD NEWS picture of the day for Friday, 4 December 2026.

Deterministic, offline Pillow rendering: a 1024x1024 PNG laid out as a
3-column x 17-row grid of 49 story cells. Running this module as a script
writes entry.png beside it.
"""

import os

from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
GRID_LEFT = 20
GRID_RIGHT = 1004
GRID_TOP = 100
GRID_BOTTOM = 992
COLS = 3
ROWS = 17

BG = (16, 20, 24)
ALT = (20, 25, 31)
GRID = (30, 36, 43)
TEXT = (238, 241, 244)
BODY = (214, 219, 224)
MUTED = (138, 145, 153)
ACCENT = (232, 86, 63)
BLUE = (94, 122, 153)
CHIP_BG = (35, 42, 50)
CHIP_TEXT = (184, 192, 200)
WHITE = (255, 255, 255)

CHIP_H = 13
CHIP_GAP = 4
CHIP_PAD = 4
LINE_H = 13

FONT_DIRS = (
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/dejavu",
    "/usr/share/fonts/TTF",
    "/usr/local/share/fonts",
    "/Library/Fonts",
    "/System/Library/Fonts",
)

STORIES = [
    {"date": "4 DEC", "region": "USA", "field": "ECONOMY", "headline": "US November jobs report released \u2014 last big data before Fed's 9 Dec rate decision"},
    {"date": "4 DEC", "region": "USA", "field": "DEFENCE", "headline": "Trump delivers keynote at Reagan National Defense Forum in Simi Valley"},
    {"date": "4 DEC", "region": "USA", "field": "TECH", "headline": "Trump tours TSMC groundbreaking in Phoenix as fifth chip-fab phase begins"},
    {"date": "4 DEC", "region": "USA", "field": "CULTURE", "headline": "'Violent Night 2' opens in US cinemas; DuVernay's '14th' hits Netflix"},
    {"date": "4 DEC", "region": "EUROPE", "field": "ECONOMY", "headline": "OECD publishes Economic Outlook in Paris \u2014 projections for G20 and partners"},
    {"date": "4 DEC", "region": "EUROPE", "field": "SPORT", "headline": "LaLiga Friday round: Alaves host Espanyol as Spanish league plays on"},
    {"date": "4 DEC", "region": "ASIA", "field": "ECONOMY", "headline": "India's RBI ends 3-day rate meeting; inflation at 6.09% runs above 6% target"},
    {"date": "4 DEC", "region": "ASIA", "field": "POLITICS", "headline": "Ladakh votes for 8 hill development councils \u2014 1.87 lakh electors, 100 seats"},
    {"date": "4 DEC", "region": "ASIA", "field": "POLITICS", "headline": "Modi visits Tirupati as opposition protests over delimitation bill"},
    {"date": "4 DEC", "region": "ASIA", "field": "SPORT", "headline": "ONE Friday Fights 181 tops 14-bout card at Lumpinee Stadium, Bangkok"},
    {"date": "4 DEC", "region": "AFRICA", "field": "SOCIETY", "headline": "Ghana marks Farmers' Day with national holiday honouring farmers, fishers"},
    {"date": "4 DEC", "region": "AFRICA", "field": "SPORT", "headline": "Kaizer Chiefs face Milford in South African Premiership, Durban"},
    {"date": "4 DEC", "region": "SPACE", "field": "SCIENCE", "headline": "SpaceX Falcon 9 launches MDA CHORUS radar satellites from Cape Canaveral"},
    {"date": "4 DEC", "region": "SPACE", "field": "SCIENCE", "headline": "Falcon 9 launches NROL-132 spy-satellite batch from Vandenberg, California"},
    {"date": "4 DEC", "region": "UN", "field": "POLITICS", "headline": "First review conference of UN nuclear-ban treaty (TPNW) closes in New York"},
    {"date": "4 DEC", "region": "AMERICAS", "field": "POLITICS", "headline": "Canada: Ontario's new labour minister Trevor Jones gives inaugural address"},
    {"date": "4 DEC", "region": "AFRICA", "field": "SPORT", "headline": "CAF Champions League: MC Alger host Zamalek in group-stage tie"},
    {"date": "4 DEC", "region": "EUROPE", "field": "SPORT", "headline": "Bundesliga's Friday-night fixture opens the German league weekend"},
    {"date": "4 DEC", "region": "USA", "field": "CULTURE", "headline": "'De Gaulle - Part II: Liberty' opens in US theatres and on digital"},
    {"date": "4 DEC", "region": "ASIA", "field": "SPORT", "headline": "Indian Super League: Odisha FC host Bengaluru FC in Bhubaneswar"},
    {"date": "3 DEC", "region": "UKRAINE", "field": "CONFLICT", "headline": "Russian drone wave kills 17 across Ukraine; German embassy damaged in Kyiv"},
    {"date": "3 DEC", "region": "UKRAINE", "field": "CONFLICT", "headline": "Kharkiv bus-terminal strike kills six as Russia hits energy sites"},
    {"date": "3 DEC", "region": "NATO", "field": "POLITICS", "headline": "NATO ministers meet in Brussels; Rubio warns Ukraine war risks spreading"},
    {"date": "3 DEC", "region": "EUROPE", "field": "POLITICS", "headline": "Germany rejects shooting down Russian missiles over Ukraine; no consensus"},
    {"date": "3 DEC", "region": "EUROPE", "field": "POLITICS", "headline": "Poland accuses Russia of death squads and saboteurs on alliance soil"},
    {"date": "3 DEC", "region": "RUSSIA", "field": "CONFLICT", "headline": "Russia says 850+ Ukrainian drones downed overnight; 3 dead in Bryansk"},
    {"date": "3 DEC", "region": "USA", "field": "TECH", "headline": "Nvidia general counsel testifies on Capitol Hill over chips smuggled to China"},
    {"date": "3 DEC", "region": "UK", "field": "CULTURE", "headline": "Oxford names 'slopaganda' its Word of the Year for 2026"},
    {"date": "3 DEC", "region": "USA", "field": "ECONOMY", "headline": "Dollar near 21-month high; euro sinks to 20-month low of $1.0851"},
    {"date": "3 DEC", "region": "USA", "field": "JUSTICE", "headline": "Federal judge pauses Fort Hood shooter Nidal Hasan's execution"},
    {"date": "3 DEC", "region": "UN", "field": "HEALTH", "headline": "Guterres: famine warnings 'flashing red' in Somalia, S.Sudan, Sudan \u2014 $2.8bn gap"},
    {"date": "3 DEC", "region": "CONGO", "field": "HEALTH", "headline": "Oxfam: aid cuts gave Congo's record Ebola outbreak a 2-month head start"},
    {"date": "3 DEC", "region": "CONGO", "field": "HEALTH", "headline": "Congo Ebola toll: 12,000+ cases, 6,000+ deaths in deadliest outbreak ever"},
    {"date": "3 DEC", "region": "AFRICA", "field": "POLITICS", "headline": "Ghana hosts 13 ex-African leaders for 'Whither Africa' dialogue in Accra"},
    {"date": "3 DEC", "region": "LATAM", "field": "ECONOMY", "headline": "Brazil's Q3 GDP shrinks 0.4%; Chile's October output down 1.7%"},
    {"date": "3 DEC", "region": "AFRICA", "field": "MIGRATION", "headline": "Migrant boat from Mauritania capsizes; 224 feared dead on Atlantic route"},
    {"date": "3 DEC", "region": "OCEANIA", "field": "POLITICS", "headline": "Australia backs any Bougainville deal; PNG proposes 15-year self-rule"},
    {"date": "3 DEC", "region": "OCEANIA", "field": "SPORT", "headline": "Matildas draw 1-1 with Colombia in Women's World Cup warm-up"},
    {"date": "3 DEC", "region": "ASIA", "field": "SPORT", "headline": "Four Indian women boxers reach World Cup finals in Tashkent"},
    {"date": "3 DEC", "region": "ASIA", "field": "SPORT", "headline": "India-New Zealand Test series drawn after rain washes out Christchurch day"},
    {"date": "3 DEC", "region": "ASIA", "field": "SPORT", "headline": "Chess: Sindarov takes 4-2 lead over champion Gukesh after game six"},
    {"date": "3 DEC", "region": "ASIA", "field": "POLITICS", "headline": "Kim Jong Un, Xi hold summit in Beijing \u2014 first DPRK state visit in 44 years"},
    {"date": "3 DEC", "region": "USA", "field": "DEFENCE", "headline": "Pentagon confirms China tested space-based weapon; Beijing denies hostile intent"},
    {"date": "3 DEC", "region": "ASIA", "field": "SOCIETY", "headline": "WFP: millions face harsh Afghan winter as funding shortfalls deepen hunger"},
    {"date": "3 DEC", "region": "ASIA", "field": "CONFLICT", "headline": "UNICEF: a dozen-plus children killed in Myanmar airstrikes this month"},
    {"date": "3 DEC", "region": "EUROPE", "field": "DEFENCE", "headline": "Estonian war-game: Russia would gain a foothold despite NATO defence"},
    {"date": "3 DEC", "region": "ASIA", "field": "ECONOMY", "headline": "Japan, US Treasury chiefs hold currency talks after yen breaches 160"},
    {"date": "3 DEC", "region": "EUROPE", "field": "ECONOMY", "headline": "Ireland Q3 GDP released; Sweden and Czechia report November inflation"},
    {"date": "3 DEC", "region": "AMERICAS", "field": "ECONOMY", "headline": "Canada's November labour force survey released alongside US jobs data"},
]

_font_cache = {}


def _font(size, bold=False):
    key = (size, bold)
    if key in _font_cache:
        return _font_cache[key]
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    font = None
    for directory in FONT_DIRS:
        path = os.path.join(directory, name)
        if os.path.exists(path):
            try:
                font = ImageFont.truetype(path, size)
                break
            except OSError:
                pass
    if font is None:
        try:
            font = ImageFont.truetype(name, size)
        except OSError:
            font = ImageFont.load_default()
    _font_cache[key] = font
    return font


def _text_width(font, text):
    if hasattr(font, "getlength"):
        return font.getlength(text)
    return font.getbbox(text)[2]


def _wrap(text, font, max_width, max_lines=2):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if _text_width(font, trial) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) <= max_lines:
        return lines

    kept = lines[: max_lines - 1]
    remaining = " ".join(lines[max_lines - 1:]).rstrip()
    suffix = "\u2026"
    candidate = ""
    for word in remaining.split():
        trial = word if not candidate else candidate + " " + word
        if _text_width(font, trial + suffix) <= max_width:
            candidate = trial
        else:
            break
    if not candidate:
        candidate = remaining
    while candidate and _text_width(font, candidate + suffix) > max_width:
        candidate = candidate[:-1].rstrip()
    kept.append(candidate.rstrip() + suffix)
    return kept


def _chip(draw, x, y, text, font, fill, text_fill):
    width = int(_text_width(font, text) + CHIP_PAD * 2 + 0.5)
    draw.rounded_rectangle([x, y, x + width, y + CHIP_H], radius=3, fill=fill)
    draw.text((x + CHIP_PAD, y + CHIP_H / 2), text, font=font, fill=text_fill, anchor="lm")
    return width


def render_to(path="entry.png"):
    if len(STORIES) > ROWS * COLS:
        raise ValueError("too many stories for the grid size")

    image = Image.new("RGB", (CANVAS, CANVAS), BG)
    draw = ImageDraw.Draw(image)

    title_font = _font(42, bold=True)
    date_font = _font(18, bold=True)
    subtitle_font = _font(11)
    chip_font = _font(9, bold=True)
    body_font = _font(12)
    footer_font = _font(10)

    cell_w = (GRID_RIGHT - GRID_LEFT) / COLS
    cell_h = (GRID_BOTTOM - GRID_TOP) / ROWS

    for row in range(ROWS):
        y0 = int(round(GRID_TOP + row * cell_h))
        y1 = int(round(GRID_TOP + (row + 1) * cell_h))
        if row % 2 == 1:
            draw.rectangle([GRID_LEFT, y0, GRID_RIGHT, y1], fill=ALT)

    for col in range(COLS + 1):
        x = int(round(GRID_LEFT + col * cell_w))
        draw.line([x, GRID_TOP, x, GRID_BOTTOM], fill=GRID, width=1)
    for row in range(ROWS + 1):
        y = int(round(GRID_TOP + row * cell_h))
        draw.line([GRID_LEFT, y, GRID_RIGHT, y], fill=GRID, width=1)

    draw.text((GRID_LEFT + 8, 16), "WORLD NEWS", font=title_font, fill=TEXT)
    draw.text((GRID_RIGHT - 8, 22), "Friday, 4 December 2026", font=date_font, fill=WHITE, anchor="ra")
    draw.text((GRID_RIGHT - 8, 50), "The day in 49 stories", font=subtitle_font, fill=MUTED, anchor="ra")
    draw.line([GRID_LEFT + 8, 91, GRID_RIGHT - 8, 91], fill=ACCENT, width=2)

    inner_width = int(cell_w - 16)
    for index, story in enumerate(STORIES):
        row, col = divmod(index, COLS)
        x0 = int(round(GRID_LEFT + col * cell_w))
        y0 = int(round(GRID_TOP + row * cell_h))

        cx = x0 + 8
        cy = y0 + 4
        date_color = ACCENT if story["date"].startswith("4") else BLUE
        cx += _chip(draw, cx, cy, story["date"], chip_font, date_color, WHITE) + CHIP_GAP
        cx += _chip(draw, cx, cy, story["region"], chip_font, CHIP_BG, CHIP_TEXT) + CHIP_GAP
        _chip(draw, cx, cy, story["field"], chip_font, CHIP_BG, CHIP_TEXT)

        text_x = x0 + 8
        text_y = cy + CHIP_H + 5
        for line_index, line in enumerate(_wrap(story["headline"], body_font, inner_width)):
            draw.text((text_x, text_y + line_index * LINE_H), line, font=body_font, fill=BODY)

    draw.text(
        (CANVAS // 2, 1008),
        "make.fun \u00b7 picture of the day \u00b7 4 December 2026",
        font=footer_font,
        fill=MUTED,
        anchor="mm",
    )

    image.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    render_to(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
