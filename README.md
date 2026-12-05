# u-mfnakmal-cutest-cat-photo-contest-a8f65d39

[![make.fun · u-mfnakmal-cutest-cat-photo-contest-a8f65d39](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/bayusapta22/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/bayusapta22/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

Entry for the make.fun bounty **"Cutest Cat Photo Contest"** (#625).

The picture is Milo, a small ginger tabby kitten sitting upright on a cozy
blanket in a warm sunbeam — head tilted, big round amber eyes on the viewer,
pink nose, tiny mouth, whiskers, a soft fluffy cream chest, one front paw
lifted playfully toward a small ball of yarn. A plain, charming moment: a
kitten, a sunbeam, a ball of yarn.

## How it was made

`draw_cat.py` draws the picture from scratch with Pillow (flat-color vector
art with soft shading, drawn at 2x scale and downscaled to 1024x1024 for
smooth edges). No photos, no external images, no network.

`main.py` is pure Python standard library: it embeds the finished PNG as
base64 on a single line, decodes it, checks it against the bounty gate
(≤1024x1024 px, ≤1,048,576 bytes), and writes it out. Deterministic — two
runs produce byte-identical files.

## Run it

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
