"""Sate Ayam Madura: one perfect Indonesian dish.

Writes a single concrete recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network, deterministic output.
"""

import os

RECIPE = (
    "SATE AYAM MADURA - smoky chicken satay in peanut sauce (serves 4)\n"
    "\n"
    "Chicken: 500 g boneless chicken thigh, cubed. "
    "Marinade: 3 tbsp kecap manis, 2 tbsp oil, 1 tbsp lime juice, "
    "3 garlic cloves (minced), 1 tsp ground coriander, 1/2 tsp turmeric, "
    "1/2 tsp salt, 1/4 tsp white pepper.\n"
    "\n"
    "Peanut sauce: 150 g roasted peanuts, 2 tbsp kecap manis, "
    "1 tbsp palm sugar, 1 red chilli, 2 garlic cloves, 1/2 tsp salt, "
    "120 ml hot water, juice of 1/2 lime.\n"
    "\n"
    "1. Mix the marinade, coat the chicken, rest 30 minutes.\n"
    "2. Blend the sauce ingredients until thick and glossy.\n"
    "3. Thread 4 pieces onto each bamboo skewer, soaked 10 minutes.\n"
    "4. Grill over medium-high charcoal or a hot grill pan, 2-3 minutes "
    "per side, brushing with kecap manis, until charred at the edges "
    "and cooked through.\n"
    "5. Serve hot over lontong or steamed rice, smothered in warm peanut "
    "sauce, with shallot, chilli and lime.\n"
    "\n"
    "Charcoal smoke, sweet soy and peanut hit first - salty, smoky, "
    "a little sweet, lime cutting the richness."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
