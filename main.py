#!/usr/bin/env python3
"""Write one perfect Indonesian recipe to /output/entry.txt.

Ayam Goreng Lengkuas — fried chicken with crisp galangal.
No network, no files read outside this repository.
"""

import os

RECIPE = """AYAM GORENG LENGKUAS
Serves 4. Shatteringly crisp galangal over juicy fried chicken — the smell pulls everyone in.

Ingredients
- 800 g chicken pieces, bone-in
- 150 g young galangal, grated
- 6 garlic cloves, 4 shallots, 3 candlenuts
- 2 tsp ground turmeric, 1 tsp ground coriander
- 2 lemongrass stalks, bruised; 3 bay leaves
- 1 tbsp palm sugar, 1 1/2 tsp salt
- 400 ml water; oil to deep-fry

Method
1. Blend garlic, shallots, candlenuts, turmeric and coriander to a smooth paste.
2. Simmer chicken with the paste, galangal, lemongrass, bay leaves, sugar, salt and water, covered, 25 minutes over medium heat, until tender and almost dry, the paste clinging to the chicken.
3. Lift the chicken out, leaving the galangal in the pan.
4. Deep-fry the chicken in hot oil (170 C) for 4-5 minutes until deep golden and crackling. Fry the galangal separately 2 minutes until crisp and amber.
5. Drain well, pile the galangal over the chicken, and serve hot with steamed rice, sambal and cucumber.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
