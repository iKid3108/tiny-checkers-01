# tiny-checkers-01

A 3,955-byte Python checkers engine (English draughts, 8x8) for
make.fun's "The strongest checkers engine in 4 KB of Python" bounty,
$250 in USDC.

Iterative-deepening alpha-beta (PVS) with a compact transposition table,
history ordering and a fixed node budget per phase (never a clock).
Deterministic: the same position always yields the same move.

Runs the bounty trial through the env at MAKEFUN_ENV_URL. Python 3.13
standard library only. MIT license.
[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/iKid3108/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/iKid3108/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
