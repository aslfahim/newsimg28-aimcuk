# One Day, Hour by Hour — 28 November 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261128-blue)](https://make.fun/bounty/news-image-20261128)

**Bounty:** [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128) — $100 prize pool, 50 paid places.

## The image

A **TIMELINE RIBBON**: one chronological ribbon running 00:00 → 24:00 across
the page in four 6-hour bands (Overnight / Morning / Afternoon / Evening).
All **40 stories** from Saturday 28 November 2026 are pinned to their hour
on the ribbon spine, colour-coded by region (8 regions), with the day's four
lead events enlarged: the Kunar school blast, the record Russian drone
shoot-down claim, the US disabling a ship breaching the Iran blockade, and
Macy's 100th parade marching a day late after its first-ever storm
postponement.

## How it works

- `gen_image.py` — PIL renderer that draws `entry.png` (1024×1024, ≤1 MiB)
  deterministically; two runs are byte-identical.
- `main.py` — stdlib-only entrypoint: verifies the PNG (magic bytes, exact
  1024×1024, ≤1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Topics

`news-image-20261128`, `make-fun`, `world-news`, `28-november-2026`,
`timeline`, `data-visualization`
