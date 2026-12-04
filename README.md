# THE WORLD TODAY — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbar9696/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbar9696/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One day's world news in one image: **Friday 4 December 2026**, as a
front page. Twenty-five stories, all first reported on 4 December 2026,
across six regions and twelve fields. Drawn by hand with Pillow — no
photographs, no garbled text, legible at about 300 pixels across.

Bounty: https://make.fun/bounty/news-image-20261204

## The image

`entry.png` — 1024×1024, 175,555 bytes.

- **Masthead:** THE WORLD TODAY — Friday 4 December 2026.
- **Top 3:** Kyiv mourns its dead · Choi verdict: three guilty ·
  Missile at Riyadh stopped.
- **Numbers strip:** 13 killed in Kyiv in 2 days · 40 nations meet in Paris ·
  670 ships on the EU blacklist · KOSPI closes 5,241 (-5.01%) ·
  90,000 US jobs expected today.
- **Stories 4–19:** Kim comes home · Italy stops for a day ·
  Yoon gets 23 years · Woolworths' fake drops · Paris hunts the shadow fleet ·
  Bolton's day in court · UN condemns Nyala strike · US jobs due today ·
  Seoul's wild ride · RBI hikes to 6.00% · Bitcoin near 2-year low ·
  Falcon 9 set for launch · NSW ends logging · Sydney sweats ·
  1 in 3 face abuse at work · Korea marks $1tn exports.
- **Also today:** Oil steadies near $93 · US baulks at BBC fee plan ·
  Stars' shoes for Gaza kids · Lecornu to speak Monday ·
  China previews air show · Berlin: Kyiv strike a "provocation".
- **NOT TODAY strip:** big news with the wrong date, deliberately left out —
  Nvidia chief's Senate hearing (Thu 3 Dec), Trump signs permits law
  (Thu 3 Dec), González returns to Venezuela (Thu 3 Dec),
  Gaia's 2.8bn-star map (Wed 2 Dec).
- Every claim is labelled **OFFICIAL** (from the authority itself),
  **REPORTED** (from news reporting) or **CLAIM** (one party's claim,
  not independently confirmed).

## The stories (all first reported 4 December 2026)

| # | Story | Sources |
|---|-------|---------|
| 1 | Kyiv holds a Day of Mourning for 13 people killed in 2–3 Dec Russian daytime strikes | Kyiv mayor's office; Reuters; AP |
| 2 | Jury convicts Alex Kwong, his father and brother of murdering socialite Abby Choi in 2023; judge calls it "slaughter" | Reuters; AP; Dimsum Daily; The Times |
| 3 | Saudi-led coalition says it intercepted a Houthi cruise missile headed for Riyadh on Friday morning, second day running | CNTravellerME; thezioneer |
| 4 | Kim Jong Un returns home at dawn after his first state visit to China | KCNA via Reuters; Korea JoongAng Daily |
| 5 | Italy's 24-hour general strike halts trains, flights and schools | Il Fatto Quotidiano; FS Group; ENAC |
| 6 | Appeals court cuts ex-president Yoon's jail term to 23 years | Reuters; Yonhap |
| 7 | Federal Court: Woolworths' "Prices Dropped" tickets misled shoppers on 266 goods; same day the chain reports a 14m-record customer database was accessed | Reuters; ABC (AU); Inside Retail |
| 8 | 40 nations meet in Paris to step up boardings of Russia's shadow fleet | Reuters; AFP |
| 9 | Ex-NSA chief John Bolton due to be sentenced; prosecutors seek five years | AP; AFP |
| 10 | UN chief condemns drone hit on an aid guesthouse in Nyala, Darfur; no one hurt | UN; ReliefWeb; Al Jazeera |
| 11 | US November jobs report due 8:30am ET; ~90,000 jobs expected, jobless 4.1% | Morningstar; Newsquawk; Investopedia |
| 12 | KOSPI opens 1.83% higher at 5,619, tops 5,680, then plunges 5.01% to close at 5,241.55 as foreigners sell 1.35tn won | en.bloomingbit.io; finance.biggo.com; Infomaxai |
| 13 | RBI hikes its repo rate 50 bps to 6.00% as inflation tops 6% | RBI (official); The Hindu BusinessLine; FXStreet |
| 14 | Bitcoin trades near $51,400 on Friday, close to a two-year low, a day after a ~13% slide and $2bn of liquidations | AsiaOne; TradingView; Coinlive |
| 15 | SpaceX due to launch two Canadian MDA CHORUS radar satellites from Cape Canaveral at 7:55am ET | Spaceflight Now; Florida Today |
| 16 | New South Wales will end native forest logging in state forests by July 2030, with an $810m transition package | The Aussie Corporate; One Turn (Al Jazeera, The Guardian, France 24) |
| 17 | Sydney swelters in its first major heatwave; Birdsville tops 43C as NSW runs 8–12C above average | One Turn (Al Jazeera, The Guardian, France 24) |
| 18 | eSafety survey: one in three workers faced tech-facilitated abuse in three years; only 15% reported it | Medianet; The Aussie Corporate |
| 19 | President Lee celebrates $1tn in annual exports at Trade Day; Samsung takes a record $200bn export award | Seoul Economic Daily; Korea JoongAng Daily; Yonhap |
| 20 | Oil steadies near $93 a barrel as rising US supply offsets war fears | Reuters; Morningstar |
| 21 | Washington "concerned" as Britain weighs extending the £180 BBC licence fee to streaming viewers; 1.1m sign a petition | BBC/Sky News; The Times |
| 22 | Winslet, Hamilton and Moss donate signed shoes to a charity auction for children in Gaza and East Africa | Al Jazeera |
| 23 | France's PM Lecornu will address the student crisis on 7 Dec, his office says Friday | Sortiraparis |
| 24 | China previews its Zhuhai air show, opening Monday: stealth jets and drones on display | Reuters; BusinessWorld |
| 25 | Germany's defence minister calls the drone strike near its Kyiv embassy a "provocation" | Pollar; The Berlin Eye |

## Files

- `generate.py` — draws `entry.png` with Pillow + DejaVu. Deterministic:
  run it twice and the bytes are identical.
- `main.py` — standard-library-only validator. Checks the PNG magic,
  IHDR, 1024×1024 size, the 1 MiB limit and the pinned sha256 of
  `entry.png`, then copies it to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## Reproduce

```sh
python3 generate.py        # writes entry.png (deterministic)
python3 main.py            # validates + copies to /output
```

## License

MIT — see `LICENSE`.
