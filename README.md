# Robot Bread — Proud of the Stretch

[![bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/kiko719/robot-bread-kiko-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/kiko719/robot-bread-kiko-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard)

A tiny, earnest kitchen robot — dusted head to toe in flour, chef hat
crooked, flour handprints on its belly — proudly holds up its
hilariously lopsided sourdough loaf. The loaf has other plans: one long
sticky dough strand stretches like rubber from the drooping bread all
the way down to the counter, while the robot's little feet stay firmly
planted and its grin never wavers. One clear comic idea, readable at
thumbnail size: pride versus physics.

Entry for the make.fun bounty "a friendly robot trying to bake":
a square 1024x1024 picture judged on character charm, comedic timing,
visual clarity, one clear comic idea, and family-friendly tone.

## Run

Stdlib-only Python 3, no dependencies:

```bash
python3 main.py
```

This validates `entry.png` (PNG signature, exactly 1024x1024, at most
1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`), verifying the copy by SHA-256.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-robot python3 main.py
```

## Files

- `entry.png` — the 1024x1024 artwork
- `main.py` — stdlib-only validator/copier
- `LICENSE` — MIT
