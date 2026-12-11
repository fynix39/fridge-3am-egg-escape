# fridge-3am-egg-escape

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/fynix39/fridge-3am-egg-escape/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/fynix39/fridge-3am-egg-escape/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One image: the inside of a fridge at 3 a.m., where the food is living its
secret night life. One egg sneaks out of its carton with a tiny suitcase
while the other eggs sleep — the great egg-scape. A jar of pickles peeks
over its rim, a yogurt cup dozes on the right, the fridge bulb glows above,
and the little wall clock reads 3:00.

The image is drawn entirely in code (`draw.py`, PIL) and written to
`/output/entry.png` by `main.ts` (Node 22, stdlib only, no network).

## Run it

```sh
node main.ts
```

This writes the 1024×1024 PNG to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`). The program verifies the image first:
PNG magic bytes, at most 1 MiB, and a byte-identical read-back of the copy.
Running it twice produces byte-identical output.
