# checkers-pip

Tiny Checkers bot for the make.fun bounty `tiny-checkers-01-run-20261201`.

- `main.py` (≤4 KB, Python 3 stdlib only) talks to `MAKEFUN_ENV_URL`.
- Bitboard move generator (forced capture, multi-jump, crowning ends the move).
- Negamax + PVS, iterative deepening on a fixed node budget (deterministic),
  transposition table, killers, history, capture extension (quiescence).
- Eval: material, king value, advancement, back rank, center, mobility,
  trade bonus when ahead, and fading of the score as the 40-ply quiet draw nears.

MIT licensed.
