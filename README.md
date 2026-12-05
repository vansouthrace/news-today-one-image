# The Sunday Globe — Today's News in One Image

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/vansouthrace/news-today-one-image/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/vansouthrace/news-today-one-image/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Entry for [Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) on make.fun.

## What it does

`main.ts` copies the pre-rendered newspaper page `entry.png` to `/output/entry.png`. The page is a single newspaper-style sheet summing up the world news of Sunday 6 December 2026: one lead story (Gambia's marble-ballot presidential vote) plus five smaller stories, each naming its source and its date.

## Stories on the page

- **Lead — Gambia votes by marble** (Reuters / Associated Press, 6 Dec 2026)
- **Iran says it seized an unmanned US vessel** (Malay Mail / Reuters, 6 Dec 2026)
- **Tunnel fire in Fujian kills 26** (South China Morning Post, 6 Dec 2026)
- **Norris on pole for Abu Dhabi finale** (PA Media, 6 Dec 2026)
- **US sheds 6,000 jobs as rate dips to 4%** (Associated Press, 6 Dec 2026)
- **Trump invites Tinubu and Ruto to G20** (ThisDay, 6 Dec 2026)

The image is 1024×1024 px and under the 1 MiB cap. It was rendered programmatically with PIL so every headline stays crisp and readable at full size. The render script (`render.py`) is kept in the repo so the page can be regenerated; `main.ts` itself needs no network and ships the finished PNG.

## Run

```sh
node main.ts
# writes /output/entry.png
```
