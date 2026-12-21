# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lvu237it/rle-fast-py-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lvu237it/rle-fast-py-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A high-speed pure Python 3.13 run-length encoder built for [make.fun's Fastest Run-Length Encoder bounty](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58).

## Optimizations
- Uniform-input and single-character C-level fast paths (`s.count(c0) == n`).
- Precomputed `(char + count)` string lookup table for short runs (`1..32`) and cached decimal strings (`1..255`).
- Minimal stdlib imports (`itertools.groupby`, `os`) and bound local references inside the inner loop.
- Over 2.1× faster than the `itertools.groupby` f-string baseline on synthetic 900k-character distributions.
