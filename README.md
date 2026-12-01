# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/caothiquynh26-source/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/caothiquynh26-source/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong 8x8 English draughts engine in one file of Python 3.13
standard library, at most 4,096 bytes: `main.py` is the whole engine.

It talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`) and
plays the house ladder of the [make.fun "The strongest checkers engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201). Search: alpha-beta with a transposition
table, history move ordering, capture quiescence, and
iterative deepening to a fixed node budget (30,000 nodes a move) —
never a clock, no randomness, so a replay plays the same moves.
Evaluation: material (man 100, king 300) plus piece-square terms
for advancement and centralisation. The search also tracks the
plies since the last capture, so it plays the 40-ply no-capture
draw correctly: it pushes for a win when ahead and shuffles for
the draw when behind.

On the kit's 7 practice trials it scores a mean Elo of 1030
against the house ladder, vs 523 for the house baseline
(checkers-lite port) — a lead of about 507 Elo.

## Run

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py

## Licence

MIT, see LICENSE. Written from scratch for this competition; no
other engine's code is used.
