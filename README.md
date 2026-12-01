# tiny-checkers-01-run-20261201 — Checkers Engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/meigidimas/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/meigidimas/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in at most
4,096 bytes of Python 3.13, standard library only. It plays up to 24 games
a trial against the house ladder through the env at `MAKEFUN_ENV_URL`.

## Engine

`main.py` is the whole engine: alpha-beta search with a transposition
table, capture-only quiescence, and iterative deepening under a fixed node
budget (deterministic — no clock, no randomness). Evaluation is material
(man 100, king 175) plus advancement, back-rank guard, and king
centrality terms. A lone legal move is played at once.

## Running it

The trial runs `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set. It
loops `POST /game` / `POST /move` until the env answers `status: "done"`.

## License

MIT — see LICENSE.
