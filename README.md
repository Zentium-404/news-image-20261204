[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Zentium-404/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/Zentium-404/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# World News — picture of the day

A 1024×1024 PNG summarising world news for Friday, 4 December 2026. The image is
drawn entirely offline by the program with Pillow, using embedded story data —
no network access, no randomness, and no timestamps. Two runs produce
byte-identical files. The program re-draws the image with Pillow when available
and otherwise copies the committed `entry.png`; both paths work offline.

## Run

```sh
python3 main.py
```

This renders `entry.png` in the repo and copies it to `/output/entry.png`,
creating `/output` if it does not exist. To render only the image in the repo:

```sh
python3 render.py
```

## Layout

- **Header:** "WORLD NEWS" title, the date "Friday, 4 December 2026", the
  subtitle "The day in 49 stories", and a thin accent rule.
- **Grid:** 3 columns × 17 rows = 49 story cells between the header and footer.
  Each cell has a date chip (accent red/orange for 4 Dec, muted blue-gray for
  3 Dec), a region chip, a field chip, and a headline wrapped to at most two
  lines with an ellipsis when truncated.
- **Footer:** "make.fun · picture of the day · 4 December 2026".

The design is flat and high-contrast on a near-black navy background, saved as
an optimized PNG under 1 MiB.
