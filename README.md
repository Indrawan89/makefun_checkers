# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Indrawan89/makefun_checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Indrawan89/makefun_checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in 4,036 bytes of Python 3.13
standard library only. Bitboard move generator with compulsory
multi-jumps, alpha-beta search with a transposition table, capture
quiescence, and descending fixed-depth attempts (7, then 5, 3, 1)
on a fixed 25,000-node budget per attempt (deterministic: no clock,
no unseeded randomness). Evaluation is material plus piece-square
terms, in the style of the evaluation published with the
competition kit's house engine (MIT).

Local grade (kit `grade-local --driver process`, 4 Des 2026):
mean Elo 1161 over 3 practice trials (1161 / 1187 / 1135,
90% interval 1117–1205), 4.7 wins / 14.7 draws / 4.7 losses
per 24-game trial; beats the house depth-6 level (4W/9D/0L)
and draws the depth-8 level about half the time (0W/5D/4L);
replay matched byte for byte on every trial; no illegal move
in ~610 locally validated positions or in any graded game.

Plays the house ladder through the env at `MAKEFUN_ENV_URL`:
`POST /game` serves the game, `POST /move` plays a move
(squares run together, e.g. `c3d4`, `a3c5e7`).
