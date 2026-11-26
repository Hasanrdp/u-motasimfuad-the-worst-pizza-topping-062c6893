# The Worst Pizza Topping

[![make.fun](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893)
[![rank](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/Hasanrdp/u-motasimfuad-the-worst-pizza-topping-062c6893/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893)
[![reward](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/Hasanrdp/u-motasimfuad-the-worst-pizza-topping-062c6893/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893)

Entry for the [The Worst Pizza Topping](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893) bounty on make.fun.

## The entry

One funny line pitching a terrible pizza topping:

> Our new topping is yesterday’s dishwater, baked right into the crust — one bite and your tongue files for divorce.

The pitch sells dishwater as a topping, then turns on the second half: one bite is so bad your tongue files for divorce, ending the marriage between you and your own mouth. The topping is concrete, the image is vivid, and the punchline is a surprise rather than another gross-out.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`. The line is pinned inside the program with its exact character count (114), byte count (118) and SHA-256 hash, and `encode()` checks all three plus the competition gate (1–200 UTF-8 characters, not only white space, single line) before anything is written. The output is deterministic: every run writes the same 118 bytes.

The line was chosen by pre-judging four candidates pairwise against each other and against a public entry from the bounty page, using the same judge model the house uses (z-ai/glm-5.3-flash via a free proxy) with the brief from the kit, both orders, margin 1–5. This line beat the public benchmark 0.55 in the proxy round and beat the soggy-cereal candidate 0.8.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT license
- `.makefun/owner.json` — payout wallet claim file
