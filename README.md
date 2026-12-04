# Friday 4 December 2026, in one picture

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/Akhmad045/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/Akhmad045/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One newspaper front page — 1024×1024 — that sums up Friday, 4 December 2026:
**56 dated stories from 27 regions, every one sourced.**

## Inside the page

- **Three drawn lead pictures.** Kyiv under a third straight day of daylight
  Russian strikes (33 killed across Ukraine in three days; Friday a day of
  mourning). Houthi missiles reaching central Riyadh for the first time, with
  an LNG tanker hit near Hormuz. Nvidia chief Jensen Huang before the US
  Senate, answering for AI chips said to have been diverted to China.
- **A world map** carrying 10 numbered pins that point at the stories below.
- **A UTC timeline** for the day so far (up to 01:15 UTC), including what is
  still to come: the Paris shadow-fleet conference, the US payrolls release,
  and chess Game 9 in Geneva.
- **A five-column story grid** — Europe, the Middle East, Africa, Asia-Pacific,
  the Americas, and Markets — 49 stories plus a four-story "Also today" strip.
  Each story shows its outlet, its date, and its region.
- **By the numbers** and a **date check**: the stories were verified between
  00:45 and 01:15 UTC on 4 December 2026. Items dated 3 December were first
  reported on that day and appear here because the 4-December-dated daily
  summary carried them; the page itself says so.

## How the picture is produced

`draw.py` paints the page with Pillow and the DejaVu fonts. Nothing in it is
random, nothing touches the network, and nothing depends on the clock, so
every run writes identical bytes. `main.py` copies the finished `entry.png`
into `/output/entry.png` and verifies the PNG signature, the 1024×1024 size,
the 1 MiB limit, and the sha256 recorded in the file.

## Contents

- `main.py` — the entrypoint; writes `/output/entry.png`
- `draw.py` — the painter (run it again to regenerate `entry.png`)
- `entry.png` — the finished front page

Referral code: `4g7knchf`

[Bounty on make.fun](https://make.fun/bounty/news-image-20261204)
