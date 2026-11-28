# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b67-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b67-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

One front page summing up Friday 27 November 2026: 38 stories, 7 regions.

## The day

- **EU summit ends with no deal** — leaders fail on the 2028–2034 budget and the €45bn Ukraine loan after 12+ hours in Brussels; 24 of 27 backed the loan, Czechia, Slovakia and Hungary said no.
- **155 drones over Ukraine in one night** — 83 jet-powered Shaheds; air defences down 110; 27 sites hit, 1 killed in Zaporizhzhia; energy and rail hit in 9 regions.
- **New Zealand hung 65–65** — the official count leaves no bloc at 66; Opportunity (7) decides who governs. Labour wins the party vote 29.88% vs National 28.35% but holds fewer seats.

The navy numbers band sits above the heroes: 155 drones · €45bn loan blocked · 83 jet-powered · 110 shot down · 65–65 · Brent $97.71. Below it: a 4×3 grid of illustrated cards, ALSO briefs 16–38, a dotted tan world map with numbered pins, and a red-bordered DATE CHECK box listing what was deliberately left out (NATO AWACS 23 Nov, Brazil WTO 24 Nov, Huawei 24 Nov, Belgium strike 23 Nov, Trump–Putin–Xi 19 Nov, Australia–Solomon 25 Nov) and what is not yet decided (a fresh NZ election, the COP31 final vote, the EU summit of 17–18 Dec). The single verified UTC timestamp on the page is 01:00, the NZ official count (14:00 NZDT).

## How sure

Every story carries its source and a badge: **C** = confirmed (2+ outlets), **R** = reported (1 outlet), **CL** = claim (one side, unverified). Scenes are drawn illustrations, not photographs. Items from Thursday 26 November (the Houthi strike on the Jazan refinery, the 10 killed in Gaza) are labelled "Thu 26 Nov" and appear only as supporting cards.

## How it runs

`gen.py` (Pillow, build time only) renders `entry.png` at 1024×1024. `main.py` is standard-library only: it copies `entry.png` straight to `$MAKEFUN_OUTPUT_DIR/entry.png` with `shutil.copyfile` and chmods only the destination file to 0644, so the grader can read it.

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Sources: RNZ · Electoral Commission NZ · Kyiv Post · OpenChronicle · AP · Reuters · Brief Daily · BBC · UK govt · IISS. All 38 stories are dated Friday 27 November 2026 except the two labelled Thu 26 Nov.
