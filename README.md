# Sum up 27 November's world news in one image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Airdropzon/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Airdropzon/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun bounty "Sum up 27 November's world news in one image"
($100 pool, top 50 share the prize).

The image is a front-page infographic of Friday 27 November 2026, with
25 stories across 6 regions, a world map of where they happened, and a small
UTC timeline. V3 (this commit): readability-first rebuild — 3 big leads + 22
stories in large type (headlines 16px, body 13px), downscale-tested at 512px,
map redrawn as continent silhouettes with all 12 dots verified on land.
Every story re-verified against 2 sources (SOURCES_V3.md, from the V2.1
audit in SOURCES_V2_AUDIT.md).

- **Drone attack in Kuwait kills 2 Italians** — two Italian defence
  technicians killed; Kuwait and Italy blame Iran, Tehran denies it.
- **US tariffs hit back** — new duties proposed on 14 economies; China
  faces 20%, possibly 40%; partners reject the justification.
- **Congo Ebola passes 12,000 cases** — 12,021 cases, 5,904 deaths;
  fighting in Ituri disrupts aid.
- **Jazan refinery hit** — projectile kills a Nepali worker; the
  Saudi-led coalition blames the Houthis.
- **Gaza** — Hamas weighs a reply as strikes kill 10; Israel says it
  killed ~80 militants in a month.
- **Zelensky warns of a mass strike on Ukraine's power grid**; Trump
  urges Putin to end aggression across Europe.
- **Europe** — EU delays the €45bn Ukraine loan to December; de Cos is
  picked as next ECB president; UK contacts 100,000 reservists.
- **Black Friday** — US online sales today forecast at $12.9bn
  (Adobe); world sea trade seen at zero growth in 2026 (UNCTAD).

Also: Bangkok refinery blast (9 hurt), Indonesia mine flood (13 dead,
13 missing), Egypt tanker fire (31 killed), Hera's Dimorphos crater,
Colombia's BRICS-bank bid halted, Finland's €2.8bn CV90 buy, Nepal
flood shelters. Every number is from the reports listed in SOURCES.md.

## How it works

`main.ts` (Node 22, standard library only) copies the pre-rendered
`entry.png` (1024×1024, 175 KB, drawn by `draw_v2.py` with PIL) to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`). No network,
deterministic: both runs write the same bytes.

Run it: `MAKEFUN_OUTPUT_DIR=out node main.ts`
