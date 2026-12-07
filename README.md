![make.fun](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/ChristaNavisa/news-image-20261206-v5/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/ChristaNavisa/news-image-20261206-v5/reward.svg)

Entry for the [make.fun competition](https://make.fun/bounty/news-image-20261206).

# Sunday 6 December 2026 — The World in One Day

![make.fun badge](https://make.fun/badge)

One image that sums up the world's news of Sunday 6 December 2026: 29 stories
from 7 continents, drawn as 11 scenes on a single 1024x1024 page.

## What the picture holds

- A masthead with the day and three count badges: 29 stories, 7 continents,
  11 scenes.
- A gold "SUNDAY IN UTC" strip: every story below happened, or was first
  reported, on 6 December 2026 in some time zone on Earth.
- Three lead stories open the page, each with its own WHY IT MATTERS line:
  the Hamas military chief killed in a dawn strike on Gaza City; Gadi
  Eisenkot meeting his midnight deadline to present an emergency government;
  and Iran's claim that five tankers caught fire in the Strait of Hormuz,
  marked UNCONFIRMED because no independent source had confirmed it.
- Nine more scenes carry the rest of the day: the Gulf, Asia, Africa,
  European politics, European sport and science, American politics, American
  justice and weather, the Sunday sport finale, and the planet's weather.
- A closing map scene plots the day's places, with a zoom box on the
  Middle East, and a date-check footer: stories dated 4-5 December were set
  aside, so all 29 check out as 6 December news.

## How it is made

`main.py` (Python 3.13, standard library only) lays out the page and hands
the drawing to `painter.py`, a small raster kit with a 5x7 bitmap font and a
plain PNG writer. No network, no randomness, no clock: two runs write
byte-identical files.

Run it with:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Every fact was checked against reporting dated 6 December 2026 from AP,
Reuters, BBC, The New York Times, Al Jazeera, AFP, Lusa and IPMA, plus
official results (Gambia IEC, Formula 1, ESA Gaia). Claims that rest on a
single claimant are labelled as claims in the picture.
