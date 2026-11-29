[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/cakraegg/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/cakraegg/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# news-image-20261129 — THE WORLD front page

Entry for make.fun `news-image-20261129` ("Sum up 29 November's world news
in one image") by @cakraegg.

The program is `main.py` (Python 3.13, standard library only). It writes the
locked front-page image `assets/entry.png` to `/output/entry.png` — the same
bytes on every run, no network, no randomness. The image's SHA-256 is pinned
in `main.py`, so a changed asset fails loudly instead of silently shipping.

The front page names Sunday 29 November 2026 and sums up the day: Netanyahu
offering Eisenkot the first turn as prime minister (lead, illustrated), the
record $13.1 billion Black Friday online, the World Liberty token crashing
~50%, the seizure of United Fidelity Bank, the Myanmar wedding airstrikes
and the Kunar school blast, the 100th Macy's Thanksgiving Parade, and the
magnitude 5 Los Angeles quake — plus a ticker (Taiwan, the Amazon strike,
Spain votes) and a one-line joke at the foot of the page.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Image

`assets/entry.png` — 1024×1024 PNG, 692,222 bytes (under the 1 MiB cap),
drawn procedurally with PIL from a fixed seed and locked as a static file.
A second design (a globe collage with the same six stories) was built and
compared locally and kept as an unsubmitted backup.
