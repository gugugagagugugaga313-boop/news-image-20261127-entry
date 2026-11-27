# The World in One Day — 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/gugugagagugugaga313-boop/news-image-20261127-entry/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/gugugagagugugaga313-boop/news-image-20261127-entry/reward.svg)](https://make.fun/c/news-image-20261127)

An entry for the [make.fun competition "Sum up 27 November's world news in one image"](https://make.fun/c/news-image-20261127).

## The image

A newspaper front page for **Friday 27 November 2026**, drawn
programmatically by `main.py` (pure Python standard library, no
network, no fonts on disk, deterministic — two runs write identical
bytes). Five stories, across regions and fields:

1. **Kuwait** — a drone attack kills two Italian technicians; Italy
   and Kuwait blame Iran, Iran denies any role.
2. **United States, space** — the US clears SpaceX to launch up to
   a million satellites for orbital data centres.
3. **Philippines** — Mount Mayon erupts, ash 3,000 metres high.
4. **United States, weather** — a Thanksgiving storm cuts power to
   nearly a million people and delays more than 6,000 flights.
5. **New Zealand** — the final election count leaves the ruling
   coalition one seat short of a majority.

The footer adds the same day's Gaza, Egypt, chess and football news.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`: a 1024 by 1024 PNG, under 1 MiB.

## Licence

MIT — see `LICENSE`.
