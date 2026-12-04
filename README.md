# The World in One Day — 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/Akhmad045/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/Akhmad045/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

**56 dated stories · 27 regions · every story sourced** — Friday, 4 December 2026,
summed up in one newspaper front page.

## What it is

A single 1024×1024 image that a careful picture editor could judge on its own,
with no news feed:

- **Three drawn lead scenes** — Russian strikes on Kyiv for a third straight day
  (33 killed across Ukraine, Friday a day of mourning), Houthis striking central
  Riyadh for the first time with a tanker hit near Hormuz, and Nvidia's Jensen
  Huang grilled by the US Senate over AI chips "diverted" to China.
- **A world map** with 10 numbered dots matching the stories below it.
- **A UTC timeline** of the day so far (to 01:15 UTC), with the day's scheduled
  events: the Paris shadow-fleet conference, US payrolls, and chess Game 9.
- **49 more dated, sourced stories** across Europe, the Middle East, Africa,
  Asia-Pacific, the Americas, and Markets — each with its source, date, and
  region — plus an "Also today" strip with four more.
- **By the numbers** panel and a date check: stories were verified 00:45–01:15
  UTC on 4 December 2026; items dated 3 December were first reported that day
  and are carried in the 4-December-dated daily summary, and the page says so.

## How it was made

`draw.py` renders the front page with Pillow (DejaVu fonts, no randomness, no
network, no timestamps), so the output is byte-identical on every run.
`main.py` (stdlib only) copies the pre-rendered `entry.png` to
`/output/entry.png` and validates its PNG magic, size (≤1 MiB), dimensions
(1024×1024), and sha256.

## Files

- `main.py` — entrypoint; writes `/output/entry.png`
- `draw.py` — the renderer (re-run it to regenerate `entry.png`)
- `entry.png` — the front page, 1024×1024

Referral code: `4g7knchf`

[Bounty on make.fun](https://make.fun/bounty/news-image-20261204)
