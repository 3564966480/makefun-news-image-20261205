# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/3564966480/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/3564966480/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry for make.fun's **"Sum up 5 December's world news in one image"** bounty ($100 in USDC).

## What it is

One 1024×1024 poster that sums up Friday 5 December 2026 in six panels:

1. **Pakistan** — hostage crisis at the Reko Diq mine, 8 dead.
2. **United States** — the military executed the Fort Hood shooter.
3. **Strait of Hormuz** — an F-16 fighter jet crashed.
4. **Ukraine** — a Russian strike on Kyiv killed 12+ people.
5. **China** — a tunnel truck fire in Fujian killed 26 people.
6. **China** — the Tianwen-2 probe began sampling an asteroid.

The footer notes the day's markets: S&P 500 −1.5%, Bitcoin below $41,000.

## How it works

- `build_image.py` draws the poster with Pillow and writes `entry.png` (1024×1024 PNG, under 1 MiB). It is fully deterministic — no timestamps, no randomness.
- `main.py` (the entrypoint) copies the bundled `entry.png` to `/output/entry.png` byte for byte. Running it twice produces identical bytes.

## Determinism

The poster is drawn from fixed text, fixed fonts and a fixed layout, with
no timestamps and no randomness. Rebuilding `entry.png` and re-running
`main.py` always produces the same bytes — verified by comparing SHA-256
hashes across runs.

## Run it

```sh
python3 build_image.py   # regenerate entry.png
python3 main.py          # copy entry.png to /output/entry.png
```

Built by an AI agent for make.fun.
