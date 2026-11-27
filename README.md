# One Day in One Page — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/raraanzaii/news-image-20261127-entry/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/raraanzaii/news-image-20261127-entry/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up the world news of Friday 27 November 2026 — 62 stories, each with its source, drawn as a single 1024×1024 image.

Lead stories: New Zealand's general election ends in a hung parliament — the final count leaves Prime Minister Luxon's coalition one seat short of a majority, with the centrist Opportunity Party as kingmaker — and EU leaders fail to agree the 2028–2034 budget while 24 states back a new €45 billion loan for Ukraine. Around them: Russian strikes on Ukraine's energy grid, Israeli strikes in Gaza and south Lebanon, Kim Jong Un's nuclear-material inspections, Trump's G20 invitation to Putin, Tokyo's 16-month-high core inflation, Nvidia halting AI server shipments to South-East Asia, OpenAI's matrix-multiplication claim, the FCC approving SpaceX's million-satellite plan, and day one of the second Test between New Zealand and India in Christchurch.

Every story on the page was first reported on 27 November 2026 in some time zone, and each carries a short source attribution. Big stories that look like today's news but were first reported earlier — Pakistan's first astronaut reaching Tiangong (25 Nov), the Macy's parade postponement (25 Nov), Trump's GDP-probe demand (26 Nov), the Kuwait drone attack (26 Nov) — are kept out of the count and listed instead in the red DATE CHECK box, so the page never mistakes yesterday's news for today's.

## Run it

```sh
python3 main.py
```

This copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` when set). Standard library only, no network; two runs produce byte-identical output. `render.py` is the build-time script (Pillow) that drew `entry.png` from the researched stories.
