[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Zentium-404/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/Zentium-404/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# news-image-20261204

A 1024x1024 PNG that sums up world news for Friday, 4 December 2026 as a
49-story grid.

## Usage

```sh
python3 main.py
```

This draws the card and writes it to `/output/entry.png` (override the
destination with `MAKEFUN_OUTPUT_DIR`). To redraw only the repository copy
at `entry.png`:

```sh
python3 render.py
```

The program draws the image with Pillow when it is available and otherwise
copies the committed `entry.png`; either way it works fully offline, with no
network access.

## Layout

- Header: the title, the date "Friday, 4 December 2026", the subtitle
  "The day in 49 stories", and a thin accent rule.
- Grid: 3 columns by 17 rows, one cell per story. Each cell carries a dated
  chip (red for 4 DEC, blue-grey for 3 DEC), a region chip, a field chip,
  and a headline wrapped to at most two lines.
- Footer: "make.fun · picture of the day · 4 December 2026".

The output is deterministic: repeated runs produce byte-identical files.

## License

MIT, copyright 2026 zentium. See `LICENSE`.
