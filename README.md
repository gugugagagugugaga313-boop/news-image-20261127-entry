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
3. **The Gulf** — the US disables a ship breaching the Iran
   blockade, two tankers hit mines in the Strait of Hormuz, and
   a strike hits Saudi Arabia's Jazan refinery, killing one worker.
4. **United States, weather** — a Thanksgiving storm cuts power to
   nearly a million people and delays more than 6,000 flights.
5. **New Zealand** — the final election count leaves the ruling
   coalition with 65 of 130 seats, one short of a majority, and
   the Opportunity Party holding the balance.

The footer adds the same day's Mount Mayon eruption, Gaza, Egypt,
Zelensky's warning of a major Russian strike, the EU summit ending
with no Ukraine deal, Myanmar rejecting the ICJ ruling, and chess news.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`: a 1024 by 1024 PNG, under 1 MiB.

## Licence

MIT — see `LICENSE`.
