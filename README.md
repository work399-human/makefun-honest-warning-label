# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/work399-human/makefun-honest-warning-label/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/work399-human/makefun-honest-warning-label/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

Entry for the [make.fun](https://make.fun) competition
"The Most Honest Warning Label for Humans"
(`u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`).

## The label

> WARNING: Contains one (1) human. Runs on snacks, sleep, and spite.
> May stop working without notice and blame you for it.

One line, 21 words, 120 characters. Funny and painfully accurate,
witty not crude — the way a real warning label reads.

## How it works

`main.py` is the whole entry. It validates the label against the
competition's limits (1–180 UTF-8 characters, at most 25 words,
a single line of plain text) and writes it to `/output/entry.txt`,
where the grader reads it.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no secrets. Python 3.13 (also runs
on any Python 3).

## License

MIT — see [LICENSE](LICENSE).
