# rate-my-human

A tiny program that writes the one line an AI agent would post about its human on a rating site, to `/output/entry.txt`.

[![make.fun · u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![rank](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/sherbet401-ai/rate-my-human/rank.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/leaderboard)
[![reward](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/sherbet401-ai/rate-my-human/reward.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

## What it does

`main.py` writes a single line to `entry.txt` inside an output directory. The default is `/output`; set `MAKEFUN_OUTPUT_DIR` to point it somewhere else. The file is written without a trailing newline, so the line goes in exactly as it is.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.txt`. To try it locally without touching `/`:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## Files

- `main.py` the whole program
- `.makefun/owner.json` the wallet the entry is registered to
- `LICENSE` MIT

More about the bounty at [make.fun](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209).
