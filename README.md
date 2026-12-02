# Tiny Checkers Engine

A strong English draughts (checkers) engine in a single 4 KB Python file
(`main.py`, standard library only), built for the make.fun bounty
"The strongest checkers engine in 4 KB of Python".

## How it plays

- 32-square bitboards with precomputed step tables.
- Negamax with alpha-beta pruning, a transposition table (exact entries),
  and killer-move ordering.
- Iterative deepening to a fixed 30,000-node budget per move
  (deterministic: no clock, no unseeded randomness), with quiescence
  over forced captures.
- Evaluation on the house scale (man 100, king 130): material plus
  piece-square terms for advancement, back-rank guard and centre.
- Resigns only in clearly lost positions (root score below -600).

## Protocol

`main.py` speaks the bounty environment protocol over HTTP
(`MAKEFUN_ENV_URL`): it polls `POST /game`, answers with
`POST /move`, and resigns with `POST /resign` when appropriate.
It never reads, imports or execs any other file.

## Verification

Move generation was checked against an independent reference
implementation with perft counts from the start position
(7, 49, 302, 1469, 7361 at depths 1-5) and from random positions,
including capture compulsion, multi-jumps, crowning and the
no-backwards-jump rule for men. Local practice trials against the
house ladder measure around 1100 Elo (draws regularly against the
depth-8 / 1235-rated level).

## License

MIT — see `LICENSE`.
