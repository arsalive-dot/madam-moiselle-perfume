# How to Make Madam Moiselle Perfume

[![How to Make Madam Moiselle Perfume](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=madam-moiselle-perfume)
[![Rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/arsalive-dot/madam-moiselle-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=madam-moiselle-perfume)
[![Reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/arsalive-dot/madam-moiselle-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=madam-moiselle-perfume)

A [make.fun](https://make.fun) entry for the **How to Make Madam Moiselle Perfume** bounty: a small
program that writes one short DIY recipe for making Madam Moiselle perfume at home — an original
"inspired by" recreation of its scent from the public notes.

## The recipe

> Madam Moiselle: 20ml alcohol. Top 4 orange, 3 mandarin, 3 bergamot, 2 orange blossom; heart 3 Turkish rose, 2 jasmine, 2 ylang ylang, 1 mimosa; base 2 patchouli, 2 white musk, 2 vanilla, 1 vetiver, 1 tonka, 1 opoponax. Macerate 4 wks, shake. Patch-test; flammable, off eyes.

## How it works

`main.py` (stdlib only) writes the recipe to `/output/entry.txt` via a temp
file + `os.replace`, mode 644. Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
