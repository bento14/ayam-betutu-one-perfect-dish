"""One Perfect Dish: Ayam Betutu (Bali).

Writes a single concrete Indonesian recipe to /output/entry.txt.
The gate requires UTF-8 text of 1-1000 characters; this recipe is
984 characters, with amounts for every ingredient and clear steps
a home cook can follow.

The recipe is held as three paragraphs (title, ingredients, method)
and joined with blank lines, so the text reads as one dish from
title to serving suggestion.
"""

import os

TITLE = "AYAM BETUTU - Bali's slow-roasted chicken in spice paste (serves 4)"

INGREDIENTS = (
    "Ingredients: 1 whole chicken (1.4 kg); 8 shallots, 6 garlic cloves,\n"
    "5 red chillies, 3 cm ginger, 3 cm galangal, 3 cm fresh turmeric,\n"
    "2 stalks lemongrass, 4 candlenuts, 1 tsp shrimp paste, 1 tsp coriander,\n"
    "1/2 tsp black pepper, 2 tsp salt, 1 tbsp palm sugar, 3 kaffir lime\n"
    "leaves, 2 bay leaves, 2 tbsp coconut oil, banana leaf for wrapping."
)

METHOD = (
    "Pound everything except the chicken and banana leaf into a smooth,\n"
    "golden paste. Rub it over the bird and inside the cavity; rest\n"
    "30 minutes so the spices sink in. Wrap tightly in banana leaf, then\n"
    "foil, the way Balinese kitchens seal in the steam. Roast at 160\u00b0C\n"
    "for 2 hours, until the meat falls off the bone and the juices run\n"
    "clear. Rest 10 minutes. Unwrap at the table: smoke, lemongrass and\n"
    "turmeric rise off the leaf, and the flesh turns saffron-gold,\n"
    "shredding at a touch. Carve, spoon the dark, oily paste over each\n"
    "piece, and serve with warm rice and sambal matah."
)

GATE_MIN = 1
GATE_MAX = 1000
OUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the three paragraphs into the single entry text."""
    return "\n\n".join([TITLE, INGREDIENTS, METHOD])


def main() -> None:
    text = build_entry()
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(f"entry length {len(text)} outside gate 1-1000")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
