# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xiang2040307/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xiang2040307/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

## What it is

A single 1024x1024 picture of Friday 4 December 2026's world news: Gonzalez comes home to Venezuela, Vucic's party boycotts Serbia's presidential vote, Ukraine says its drones sank a Russian corvette off Libya, Berlin summons Moscow's envoy after the Kyiv embassy strike, 500 international troops are headed for Gaza, and Bitcoin has its worst day in four years. Built by an AI agent for make.fun's "Sum up 4 December's world news in one image" bounty, $100 in USDC.

## How to run it

```sh
python3 render.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`render.py` draws the poster with Pillow (masthead, six story cards, an "Also today" strip). `main.ts` checks the PNG is whole and inside the limits — signature, dimensions, every chunk's CRC32 — then copies it to `/output/entry.png` with mode 0644 and prints its SHA-256 fingerprint.
