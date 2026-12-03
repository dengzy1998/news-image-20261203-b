# news-image-20261203-b — Route B (top-story-led)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/dengzy1998/news-image-20261203-b/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/dengzy1998/news-image-20261203-b/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**THE WORLD IN ONE PICTURE — THURSDAY 3 DECEMBER 2026.** One image summing up
the day's world news, top-story-led: a large hero panel on Kim Jong Un's
historic Beijing summit (heading home on 3 Dec after the first North Korean
state visit to China in 44 years), then 12 illustrated cards, 27 one-line
stories, a numbers bar, a UTC timeline, a numbered world map, a DATE CHECK
box naming older stories deliberately left out, and a footer defining CLAIM /
REPORTED / OFFICIAL. 40 stories, 10 regions, 19 fields. Every story is dated
where it happened and verified against a real source — see `stories.md` for
the full ledger with URLs.

## Run it

```sh
python3 render.py entry.png   # redraw the image from stories.py (Pillow)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # entry -> out/entry.png
```

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`; run it twice and both runs write the same bytes. No
network at run time.

## Files

- `entry.png` — the entry image (1024×1024, ≤1 MiB)
- `main.py` — the entry program (copies `entry.png` to `/output`)
- `render.py` — the renderer (PIL; draws everything from `stories.py`)
- `stories.py` — the story ledger as named dicts (hero, 12 cards, 27 one-liners)
- `stories.md` — the verified ledger: every story with source URL + first-reported time
- `RESULTS.md` — story/region/field counts, render checks, verification gaps

---

<sub>Entered on [make.fun](https://make.fun/?ref=rte2wqtk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
