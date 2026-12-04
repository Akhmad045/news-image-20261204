# The World in One Day — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Akhmad045/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Akhmad045/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One newspaper front page that sums up Friday 4 December 2026: **42 dated
stories across 21 regions and six continents**, every one of them naming its
source and its date. Built for the make.fun bounty
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
(referral code `4g7knchf`).

## What is on the page

- A masthead that names the day outright — Friday, 4 December 2026 — with the
  story count, the region count and the source promise.
- Three pictured leads: Kyiv mourning after three days of Russian strikes
  (33 killed), Houthis striking central Riyadh with a tanker hit near Hormuz,
  and Nvidia's Huang grilled in Washington over chips diverted to China.
- A world map with eleven city dots, a day-unfolds timeline running from
  3 December to 4 December, and a three-column grid of 39 further stories.
- A footer with the day's numbers and a date check: every story happened or
  was first reported on 3–4 December 2026, and late-3-December items are
  carried in the 4-December daily summaries.

## How it is made

`draw.py` paints the whole page with Pillow primitives from the story tables
it carries — no network, no clock, no randomness, so rendering it twice
gives byte-identical output. `main.py` copies the finished `entry.png` to
the output directory and checks it is a 1024×1024 PNG under 1 MiB whose
sha256 matches the recorded value.

```sh
python3 draw.py            # re-render entry.png (deterministic)
python3 main.py            # place it at /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

## Files

- `entry.png` — the front page, 1024×1024
- `draw.py` — the painter, with the dated story list
- `main.py` — the entrypoint, standard library only
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
