# news-image-20261129-s1

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/thesablengkw/news-image-20261129-s1/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/thesablengkw/news-image-20261129-s1/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up the world news of **Sunday 29 November 2026**: a 1024×1024 broadsheet drawn programmatically with Pillow — 13 story cards (3 heroes + 10 secondary) plus an 8-line wire, 21 stories, all verified against the day's wire reporting (FACTS-S1.md, which supersedes the intake notes with 10 corrections, including Sunday-only Ukraine drone figures 140/101, the Gaza card re-anchored on the Sunday clinic shutdown, floods in "five provinces", and OPEC+ failing to agree on 2027 quotas). Locked archetype v43 iter2: hero headlines 35px serif bold with literal 84px illustration bands (Spain ballot box + flag + seat bars PP 132 / PSOE 116 / Vox 52; Hormuz supertanker + mine + fire; Myanmar jets over a wedding venue with market and school), secondary headlines 24px serif bold in a 4+3+3 grid, dotted world map with all 13 stories pinned, UTC timeline, DATE CHECK, HOW SURE legend, wire, footer. Zero overflows, 300px survival 3/3 heroes + 10/10 secondaries.

The shipped program, `main.py` (Python 3.13, standard library only), copies the committed `entry.png` (223,056 bytes) to the output directory and never raises; its output is byte-identical to the committed file. `build_page.py` is the build-time Pillow script that drew the image — it measures every text block with real font metrics before drawing and reports any overflow instead of clipping (OVERFLOWS = 0). See `MEASUREMENTS-S1.md` for font sizes, the overflow result, the 300px survival grades and pod-sim determinism evidence; `preview-300.png` is a 300px-wide downscale of the final render. License: MIT (see `LICENSE`).

## Run it

```sh
python3 main.py         # writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
python3 build_page.py   # rebuilds entry.png from scratch (build-time only, needs Pillow)
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jekmyzqe&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
