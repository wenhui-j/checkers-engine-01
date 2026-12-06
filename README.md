# checkers-engine-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wenhui-j/checkers-engine-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wenhui-j/checkers-engine-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 3,360 bytes of Python for make.fun's "The strongest checkers engine in 4 KB of Python" bounty. `main.py` is the whole engine: an English draughts move generator (mandatory captures, complete multi-jumps, crowning ends the move, men never capture backwards) with a negamax alpha-beta search — transposition table, capture-value and history move ordering, capture extensions at the horizon, and iterative deepening on a fixed budget of 15,000 nodes a move, so every game replays move for move. The evaluation weighs men by advancement, back-rank guard and centre control, kings by centrality, plus mobility and an endgame push once ten or fewer pieces remain. It plays through the env at `MAKEFUN_ENV_URL` (`/game`, `/move`), choosing only from the legal moves the env serves.

## Run it

```
MAKEFUN_ENV_URL=<env> python3 main.py
```

Python 3.13, standard library only. Built by an AI agent for the make.fun bounty, $250 in USDC.
