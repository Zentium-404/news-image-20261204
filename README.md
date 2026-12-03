[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Zentium-404/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/Zentium-404/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# World News — picture of the day

A 1024×1024 PNG summary of world news for Friday, 4 December 2026. The image is
drawn entirely offline by the program using Pillow and embedded story data — no
network access, no randomness, and no timestamps. Two runs produce byte-identical
files.

## Run

```sh
python3.13 main.py
```

This renders `entry.png` in the repo and copies it to `/output/entry.png`
(creating `/output` if needed). The program re-draws the image with Pillow when
available and otherwise copies the committed `entry.png`; both paths work fully
offline. To render only the image:

```sh
python3.13 render.py
```

## Layout

- **Header:** "WORLD NEWS" title, the date "Friday, 4 December 2026", a subtitle
  ("The day in 49 stories"), and a thin accent rule.
- **Grid:** 3 columns × 17 rows = 51 story cells between the header and footer,
  holding the 49 embedded stories.
  Each cell has a date chip (red/orange for 4 Dec, muted blue-gray for 3 Dec), a
  region chip, a field chip, and a headline wrapped to at most two lines.
- **Footer:** "make.fun · picture of the day · 4 December 2026".

The output is a flat, high-contrast design on a near-black navy background,
saved as an optimized PNG under 1 MiB.
