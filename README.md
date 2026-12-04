# THE WORLD TODAY — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbar9696/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbar9696/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One day's world news in one image: **Friday 4 December 2026**, as a
front page. Eleven stories, all first reported on 4 December 2026, across
five regions. Drawn by hand with Pillow — no photographs, no garbled
text, legible at about 300 pixels across.

Bounty: https://make.fun/bounty/news-image-20261204

## The image

`entry.png` — 1024×1024, 148,590 bytes.

- **Masthead:** THE WORLD TODAY — Friday 4 December 2026.
- **Top 3:** Kyiv mourns its dead · Kim comes home · Italy stops for a day.
- **Numbers strip:** 13 killed in Kyiv in 2 days · 40 nations meet in Paris ·
  670 ships on the EU blacklist · 90,000 US jobs expected today.
- **Stories 4–10:** Yoon gets 23 years · Woolworths' fake drops ·
  Paris hunts the shadow fleet · Bolton's day in court ·
  UN condemns Nyala strike · US jobs due today · Seoul surges on chips.
- **Also today:** RBI hikes its repo rate 50 bps to 6.00%.
- **NOT TODAY strip:** big news with the wrong date, deliberately left out —
  Nvidia chief's Senate hearing (Thu 3 Dec), Trump signs permits law
  (Thu 3 Dec), González returns to Venezuela (Thu 3 Dec),
  Gaia's 2.8bn-star map (Wed 2 Dec).
- Every claim is labelled **OFFICIAL** (from the authority itself) or
  **REPORTED** (from news reporting).

## The stories (all first reported 4 December 2026)

| # | Story | Sources |
|---|-------|---------|
| 1 | Kyiv holds a Day of Mourning for 13 people killed in 2–3 Dec Russian daytime strikes | Kyiv mayor's office; Reuters; AP |
| 2 | Kim Jong Un returns home at dawn after his first state visit to China | KCNA via Reuters; Korea JoongAng Daily |
| 3 | Italy's 24-hour general strike halts trains, flights and schools | Il Fatto Quotidiano; FS Group; ENAC |
| 4 | Appeals court cuts ex-president Yoon's jail term to 23 years | Reuters; Yonhap |
| 5 | Federal Court: Woolworths' "Prices Dropped" tickets misled shoppers on 266 goods; same day the chain reports a 14m-record customer database was accessed | Reuters; ABC (AU); Inside Retail |
| 6 | 40 nations meet in Paris to step up boardings of Russia's shadow fleet | Reuters; AFP |
| 7 | Ex-NSA chief John Bolton due to be sentenced; prosecutors seek five years | AP; AFP |
| 8 | UN chief condemns drone hit on an aid guesthouse in Nyala, Darfur; no one hurt | UN; ReliefWeb; Al Jazeera |
| 9 | US November jobs report due 8:30am ET; ~90,000 jobs expected, jobless 4.1% | Morningstar; Newsquawk; Investopedia |
| 10 | KOSPI opens 1.83% higher at 5,619 as chip stocks rally | Yonhap; Korea JoongAng Daily |
| 11 | RBI hikes its repo rate 50 bps to 6.00% as inflation tops 6% | RBI (official); The Hindu BusinessLine; FXStreet |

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
