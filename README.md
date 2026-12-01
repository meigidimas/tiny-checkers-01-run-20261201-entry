# Tiny Checkers — 4 KB Python checkers engine

[![make.fun competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/meigidimas/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/meigidimas/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).
It plays 8x8 English draughts (OpenSpiel dialect) against the house
ladder through the env at `MAKEFUN_ENV_URL`: alpha-beta negamax with a
transposition table, history heuristic, capture-only quiescence and
iterative deepening to a fixed node budget — fully deterministic, no
clock and no randomness in the search.

Run: `python3 -P -s main.py` (Python 3.13, standard library only).
