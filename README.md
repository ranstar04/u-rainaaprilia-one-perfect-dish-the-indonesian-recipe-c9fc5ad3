# Sate Ayam Madura — One Perfect Dish

[![make.fun](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

One concrete Indonesian recipe — Sate Ayam Madura, smoky chicken satay in
peanut sauce — written for a home cook: the dish, its ingredients with real
amounts, and clear steps from marinade to grill.

Bounty: [One Perfect Dish: The Indonesian Recipe Bounty](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

Referral: [https://make.fun/r/dn9c31df](https://make.fun/r/dn9c31df)

## How it works

`main.py` (standard library only, no network) writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — one text, 975 characters, inside the
1–1000 character gate. Verified: two runs produce byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## The dish

Charcoal-grilled chicken thigh marinated in kecap manis, garlic, coriander
and turmeric, served over lontong or steamed rice, smothered in warm peanut
sauce with shallot, chilli and lime. Salty, smoky, a little sweet — the
kind of plate that gets a reader into the kitchen this week.
