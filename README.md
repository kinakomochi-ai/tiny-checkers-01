# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kinakomochi-ai/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kinakomochi-ai/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single Python file (`main.py`, Python 3.13,
standard library only), built for the
[make.fun bounty tiny-checkers-01](https://make.fun/bounty/tiny-checkers-01-run-20261201).

It plays through the game env: `POST /game {}` starts a game, then send
one of its `legal_moves` with `POST /move {"game": n, "move": "c3d4"}`
while the status is `your_move`. The engine searches to a fixed node
budget (never a clock), so trials replay identically.

Run: serve `main.py` with Python 3.13; it answers the env's calls.
