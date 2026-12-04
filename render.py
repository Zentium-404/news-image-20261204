"""Render the Friday 4 December 2026 world-news summary card.

The picture is drawn entirely offline with Pillow: a 1024x1024 grid of
49 dated story cells grouped under a small header and footer.
"""

import os

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 14
HEADER_HEIGHT = 100
GRID_TOP = 104
ROWS = 17
COLUMNS = 3
ROW_HEIGHT = 52
COLUMN_WIDTH = (WIDTH - 2 * MARGIN) // COLUMNS
GRID_BOTTOM = GRID_TOP + ROWS * ROW_HEIGHT

BACKGROUND = (16, 20, 24)
ROW_SHADE = (19, 24, 29)
GRID_LINE = (38, 44, 52)
TEXT = (238, 242, 246)
HEADLINE = (224, 230, 236)
MUTED = (150, 160, 170)
ACCENT = (220, 70, 48)
DATE_4DEC = (214, 66, 43)
DATE_3DEC = (70, 92, 112)
CHIP_REGION = (42, 49, 58)
CHIP_FIELD = (52, 60, 70)
CHIP_LIGHT = (214, 222, 230)

FONT_DIRECTORIES = (
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/dejavu",
    "/usr/local/share/fonts",
)

DATED = "4 DEC"
PREVIOUS = "3 DEC"


def _load_font(names, size):
    for directory in FONT_DIRECTORIES:
        for name in names:
            path = os.path.join(directory, name)
            if os.path.isfile(path):
                try:
                    return ImageFont.truetype(path, size)
                except OSError:
                    pass
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def _fonts():
    return {
        "title": _load_font(("DejaVuSans-Bold.ttf",), 40),
        "date": _load_font(("DejaVuSans-Bold.ttf",), 22),
        "subtitle": _load_font(("DejaVuSans.ttf",), 13),
        "chip": _load_font(("DejaVuSans-Bold.ttf",), 9),
        "headline": _load_font(("DejaVuSans.ttf",), 12),
        "footer": _load_font(("DejaVuSans.ttf",), 11),
    }


def _ellipsize(draw, text, font, max_width):
    mark = "\u2026"
    text = text.rstrip()
    if draw.textlength(text + mark, font=font) <= max_width:
        return text + mark
    while text and draw.textlength(text + mark, font=font) > max_width:
        text = text[:-1]
    return text.rstrip() + mark


def _wrap_headline(draw, text, font, max_width, max_lines=2):
    words = text.split()
    lines = []
    current = ""
    index = 0
    truncated = False

    while index < len(words):
        word = words[index]
        candidate = word if not current else current + " " + word
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
            index += 1
            continue

        if current:
            lines.append(current)
            current = ""
            if len(lines) >= max_lines:
                truncated = True
                break
            continue

        piece = ""
        for character in word:
            if draw.textlength(piece + character, font=font) <= max_width:
                piece += character
            else:
                break
        lines.append(piece or word[:1])
        index += 1
        if piece != word:
            truncated = True
        if len(lines) >= max_lines:
            if index < len(words):
                truncated = True
            break

    if not truncated and current:
        if len(lines) < max_lines:
            lines.append(current)
        else:
            truncated = True

    if not lines:
        lines = [""]
    if truncated:
        lines[-1] = _ellipsize(draw, lines[-1], font, max_width)
    return lines[:max_lines]


def _chip(draw, x, y, label, font, background, foreground):
    width = int(draw.textlength(label, font=font)) + 10
    draw.rounded_rectangle((x, y, x + width, y + 14), radius=3, fill=background)
    draw.text((x + 5, y + 3), label, font=font, fill=foreground)
    return x + width


def _draw_header(draw, fonts):
    draw.text((MARGIN + 12, 14), "WORLD NEWS", font=fonts["title"], fill=TEXT)

    date = "Friday, 4 December 2026"
    date_width = draw.textlength(date, font=fonts["date"])
    draw.text((WIDTH - MARGIN - 12 - date_width, 24), date,
              font=fonts["date"], fill=TEXT)

    draw.text((MARGIN + 14, 68), "The day in 49 stories",
              font=fonts["subtitle"], fill=MUTED)
    draw.rectangle((MARGIN + 12, 96, WIDTH - MARGIN - 12, 98), fill=ACCENT)


def _draw_footer(draw, fonts):
    text = "make.fun \u00b7 picture of the day \u00b7 4 December 2026"
    width = draw.textlength(text, font=fonts["footer"])
    draw.text(((WIDTH - width) / 2, GRID_BOTTOM + 9), text,
              font=fonts["footer"], fill=MUTED)


def _draw_cell(draw, fonts, x, y, story):
    left = x + 6
    chip_y = y + 6
    date = story["date"]
    date_color = DATE_4DEC if date == DATED else DATE_3DEC
    right = _chip(draw, left, chip_y, date, fonts["chip"], date_color, (255, 255, 255))
    right = _chip(draw, right + 4, chip_y, story["region"], fonts["chip"],
                  CHIP_REGION, CHIP_LIGHT)
    _chip(draw, right + 4, chip_y, story["field"], fonts["chip"],
          CHIP_FIELD, CHIP_LIGHT)

    line_y = y + 23
    max_width = COLUMN_WIDTH - 12
    for line in _wrap_headline(draw, story["headline"], fonts["headline"], max_width):
        draw.text((left, line_y), line, font=fonts["headline"], fill=HEADLINE)
        line_y += 14


def _draw_grid(draw, fonts):
    for row in range(ROWS):
        if row % 2 == 1:
            top = GRID_TOP + row * ROW_HEIGHT
            draw.rectangle((MARGIN, top, WIDTH - MARGIN, top + ROW_HEIGHT),
                           fill=ROW_SHADE)

    for column in range(COLUMNS + 1):
        x = MARGIN + column * COLUMN_WIDTH
        draw.line((x, GRID_TOP, x, GRID_BOTTOM), fill=GRID_LINE, width=1)
    draw.line((WIDTH - MARGIN, GRID_TOP, WIDTH - MARGIN, GRID_BOTTOM),
              fill=GRID_LINE, width=1)

    for row in range(ROWS + 1):
        y = GRID_TOP + row * ROW_HEIGHT
        draw.line((MARGIN, y, WIDTH - MARGIN, y), fill=GRID_LINE, width=1)

    for index, story in enumerate(STORIES):
        row, column = divmod(index, COLUMNS)
        x = MARGIN + column * COLUMN_WIDTH
        y = GRID_TOP + row * ROW_HEIGHT
        _draw_cell(draw, fonts, x, y, story)


def render(output_path="entry.png"):
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)
    fonts = _fonts()
    _draw_header(draw, fonts)
    _draw_grid(draw, fonts)
    _draw_footer(draw, fonts)
    image.save(output_path, "PNG", optimize=True)
    return output_path


def render_to(output_path="entry.png"):
    return render(output_path)


def _story(date, region, field, headline):
    return {
        "date": date,
        "region": region,
        "field": field,
        "headline": headline,
    }


STORIES = [
    _story(DATED, "USA", "ECONOMY", "US November jobs report released \u2014 last big data before Fed's 9 Dec rate decision"),
    _story(DATED, "USA", "DEFENCE", "Trump delivers keynote at Reagan National Defense Forum in Simi Valley"),
    _story(DATED, "USA", "TECH", "Trump tours TSMC groundbreaking in Phoenix as fifth chip-fab phase begins"),
    _story(DATED, "USA", "CULTURE", "'Violent Night 2' opens in US cinemas; DuVernay's '14th' hits Netflix"),
    _story(DATED, "EUROPE", "ECONOMY", "OECD publishes Economic Outlook in Paris \u2014 projections for G20 and partners"),
    _story(DATED, "EUROPE", "SPORT", "LaLiga Friday round: Alaves host Espanyol as Spanish league plays on"),
    _story(DATED, "AFRICA", "SPORT", "CAF Champions League: MC Alger host Zamalek in group-stage tie"),
    _story(DATED, "EUROPE", "SPORT", "Bundesliga's Friday-night fixture opens the German league weekend"),
    _story(DATED, "ASIA", "ECONOMY", "India's RBI ends 3-day rate meeting; inflation at 6.09% runs above 6% target"),
    _story(DATED, "ASIA", "POLITICS", "Ladakh votes for 8 hill development councils \u2014 1.87 lakh electors, 100 seats"),
    _story(DATED, "ASIA", "POLITICS", "Modi visits Tirupati as opposition protests over delimitation bill"),
    _story(DATED, "ASIA", "SPORT", "ONE Friday Fights 181 tops 14-bout card at Lumpinee Stadium, Bangkok"),
    _story(DATED, "AFRICA", "SOCIETY", "Ghana marks Farmers' Day with national holiday honouring farmers, fishers"),
    _story(DATED, "AFRICA", "SPORT", "Kaizer Chiefs face Milford in South African Premiership, Durban"),
    _story(DATED, "SPACE", "SCIENCE", "SpaceX Falcon 9 launches MDA CHORUS radar satellites from Cape Canaveral"),
    _story(DATED, "SPACE", "SCIENCE", "Falcon 9 launches NROL-132 spy-satellite batch from Vandenberg, California"),
    _story(DATED, "UN", "POLITICS", "First review conference of UN nuclear-ban treaty (TPNW) closes in New York"),
    _story(DATED, "AMERICAS", "POLITICS", "Canada: Ontario's new labour minister Trevor Jones gives inaugural address"),
    _story(DATED, "USA", "CULTURE", "'De Gaulle - Part II: Liberty' opens in US theatres and on digital"),
    _story(DATED, "ASIA", "SPORT", "Indian Super League: Odisha FC host Bengaluru FC in Bhubaneswar"),
    _story(PREVIOUS, "UKRAINE", "CONFLICT", "Russian drone wave kills 17 across Ukraine; German embassy damaged in Kyiv"),
    _story(PREVIOUS, "UKRAINE", "CONFLICT", "Kharkiv bus-terminal strike kills six as Russia hits energy sites"),
    _story(PREVIOUS, "NATO", "POLITICS", "NATO ministers meet in Brussels; Rubio warns Ukraine war risks spreading"),
    _story(PREVIOUS, "EUROPE", "POLITICS", "Germany rejects shooting down Russian missiles over Ukraine; no consensus"),
    _story(PREVIOUS, "EUROPE", "POLITICS", "Poland accuses Russia of death squads and saboteurs on alliance soil"),
    _story(PREVIOUS, "RUSSIA", "CONFLICT", "Russia says 850+ Ukrainian drones downed overnight; 3 dead in Bryansk"),
    _story(PREVIOUS, "USA", "TECH", "Nvidia general counsel testifies on Capitol Hill over chips smuggled to China"),
    _story(PREVIOUS, "UK", "CULTURE", "Oxford names 'slopaganda' its Word of the Year for 2026"),
    _story(PREVIOUS, "USA", "ECONOMY", "Dollar near 21-month high; euro sinks to 20-month low of $1.0851"),
    _story(PREVIOUS, "USA", "JUSTICE", "Federal judge pauses Fort Hood shooter Nidal Hasan's execution"),
    _story(PREVIOUS, "UN", "HEALTH", "Guterres: famine warnings 'flashing red' in Somalia, S.Sudan, Sudan \u2014 $2.8bn gap"),
    _story(PREVIOUS, "CONGO", "HEALTH", "Oxfam: aid cuts gave Congo's record Ebola outbreak a 2-month head start"),
    _story(PREVIOUS, "CONGO", "HEALTH", "Congo Ebola toll: 12,000+ cases, 6,000+ deaths in deadliest outbreak ever"),
    _story(PREVIOUS, "AFRICA", "POLITICS", "Ghana hosts 13 ex-African leaders for 'Whither Africa' dialogue in Accra"),
    _story(PREVIOUS, "LATAM", "ECONOMY", "Brazil's Q3 GDP shrinks 0.4%; Chile's October output down 1.7%"),
    _story(PREVIOUS, "AFRICA", "MIGRATION", "Migrant boat from Mauritania capsizes; 224 feared dead on Atlantic route"),
    _story(PREVIOUS, "OCEANIA", "POLITICS", "Australia backs any Bougainville deal; PNG proposes 15-year self-rule"),
    _story(PREVIOUS, "OCEANIA", "SPORT", "Matildas draw 1-1 with Colombia in Women's World Cup warm-up"),
    _story(PREVIOUS, "ASIA", "SPORT", "Four Indian women boxers reach World Cup finals in Tashkent"),
    _story(PREVIOUS, "ASIA", "SPORT", "India-New Zealand Test series drawn after rain washes out Christchurch day"),
    _story(PREVIOUS, "ASIA", "SPORT", "Chess: Sindarov takes 4-2 lead over champion Gukesh after game six"),
    _story(PREVIOUS, "ASIA", "POLITICS", "Kim Jong Un, Xi hold summit in Beijing \u2014 first DPRK state visit in 44 years"),
    _story(PREVIOUS, "USA", "DEFENCE", "Pentagon confirms China tested space-based weapon; Beijing denies hostile intent"),
    _story(PREVIOUS, "ASIA", "SOCIETY", "WFP: millions face harsh Afghan winter as funding shortfalls deepen hunger"),
    _story(PREVIOUS, "ASIA", "CONFLICT", "UNICEF: a dozen-plus children killed in Myanmar airstrikes this month"),
    _story(PREVIOUS, "EUROPE", "DEFENCE", "Estonian war-game: Russia would gain a foothold despite NATO defence"),
    _story(PREVIOUS, "ASIA", "ECONOMY", "Japan, US Treasury chiefs hold currency talks after yen breaches 160"),
    _story(PREVIOUS, "EUROPE", "ECONOMY", "Ireland Q3 GDP released; Sweden and Czechia report November inflation"),
    _story(PREVIOUS, "AMERICAS", "ECONOMY", "Canada's November labour force survey released alongside US jobs data"),
]


if __name__ == "__main__":
    destination = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render_to(destination)
    print("wrote", destination)
