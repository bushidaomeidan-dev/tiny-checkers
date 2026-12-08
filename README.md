# tiny-checkers

A checkers engine that fits in **3,916 bytes** of packed Python, built for the
[make.fun](https://make.fun) `tiny-checkers-01` contest (December 2026), where
entries are capped at 4,096 bytes and must beat the house baseline engine
(`checkers-lite`) to reach the paid places.

## How it works

- **Move generation** — bitboard-based, with compulsory capture, multi-jump
  continuation, crowning ends the turn, and the 40-ply no-capture draw rule.
  Move generation is perft-verified against known node counts.
- **Search** — negamax with principal variation search (PVS), a transposition
  table, history/killer move ordering, late-move reductions, and
  capture/crown extensions.
- **Quiescence** — capture- and crown-only search to a limited depth so the
  evaluation is not fooled by hanging pieces.
- **Evaluation** — byte-table material values plus piece-square tables covering
  mobility, runaway pieces, defensive formations, and trade opportunities.
- **Time management** — a deterministic fixed node-pool budget distributed
  across the games of a match, sized to stay inside the contest clock
  (360 s) even on a slower machine.

## Files

- `main.py` — the packed contest entry exactly as submitted (3,916 bytes).
  It speaks the contest environment protocol and is not meant to be read.
- `engine_src.py` — the readable source the packed entry was built from.

## Running it

The packed entry expects the contest environment endpoint:

```bash
export MAKEFUN_ENV_URL="your-env-url"
python3 main.py
```

For local experimentation, import `engine_src.py` and drive the search
directly.

## Contest result

Submitted 2026-12-06. In pre-submission testing the packed engine beat a
local replica of the `checkers-lite` baseline 8 wins / 9 draws / 7 losses
(+14 Elo). On the official practice board it scored Elo 936 (8W/6D/10L),
with zero illegal moves, crashes, or timeouts, ranking 15,917 of 20,363
entrants — well below the 46-entrant contender line (Elo 1,610), so it
does not advance to the final scored instances and wins no prize. The
contest's final placements (10 paid places among the 46 contenders) are
due 2026-12-29.

## License

MIT — see `LICENSE`.
