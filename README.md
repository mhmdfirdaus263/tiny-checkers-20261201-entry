# Tiny Checkers — a 4 KB Python engine

`main.py` (4,040 bytes) is a complete English-draughts engine that plays the
make.fun gauntlet over the env protocol at `MAKEFUN_ENV_URL`. It uses only the
Python standard library and never calls a model.

## How it plays

- **Bitboards** over the 32 dark squares. Moves are packed into single ints
  (from, to, crown flag, captured-piece mask); a recursive generator emits
  maximal capture sequences, and quiet moves are generated only when no
  capture exists, matching the compulsory-capture rule.
- **Search**: negamax alpha-beta with iterative deepening, a transposition
  table (probed before move generation), principal-variation search, and
  capture quiescence at the leaves — positions are only evaluated statically
  once no capture is available. Move ordering: TT move first, then captures
  by victim count, then promotions.
- **Evaluation**: material (man 100, king 165) plus piece-square terms —
  advancement, centre and home-guard bonuses for men, centralisation for
  kings — mirrored per colour.
- **Determinism**: the search is sized by a fixed node budget that scales
  only with the served piece count (`7000 + 450 × pieces`). No clock, no
  randomness in play: the same trial seed replays move-for-move. The
  Zobrist table is derived from a fixed-seed PRNG at start-up, and hashes
  are updated incrementally as moves are made.
- Draws are scored exactly: the search returns 0 once 40 plies pass without
  a capture, and the side with no legal move loses.

## Measured (practice instance trial-0, kit scorer)

Elo **1247** over the 24-game gauntlet: 7 wins, 14 draws, 3 losses —
3W/10D/1L against the depth-8 ladder engine (1235) and one loss against
nodes-32k (1285). Total thinking time 224.5 s of the 360 s clock; slowest
single move 0.92 s of the 10 s limit; no refused moves.

## Safety behaviour

Every chosen move is checked against the env's served `legal_moves` before
being sent; the client retries transient HTTP errors and, if a move call
fails, re-reads the game and falls back to a served legal move rather than
stalling the trial.
