import os

RECIPE = """SMOKY CHIPOTLE-LIME CHICKEN NOODLES - one pack (85g).
BROTH: 500ml water, sachet, 1 tbsp chipotle in adobo, 1 tsp smoked paprika, 1 tsp honey, 1 tsp soy, 1 tbsp lime juice.
ADD: 80g shredded rotisserie chicken, 60g frozen sweetcorn, 40g grated carrot, 2 spring onions, 1 egg, 15g crushed tortilla chips, 1 tsp sesame, 1 tsp chilli oil.
1. Boil water; add sachet, chipotle, paprika, honey, soy. Simmer 1 min, medium.
2. Noodles in; cook 2 min, medium-high, loosening. Add sweetcorn; 1 min more.
3. Boil the egg 6.5 min; cool, peel, halve.
4. Stir in chicken, carrot, lime; off the heat. Rest 30 sec.
5. Bowl it: noodles, broth, egg, onions, sesame, chilli oil, chips on top.
VARIATIONS: Veggie - halloumi (80g) for chicken, 1 tsp peanut butter in broth. Breakfast - orange juice for lime, 30g chorizo, fried egg.
TIPS: (1) Noodles 30 sec under packet time - they finish in hot broth. (2) Lime and chips last: bright acid, crunchy chips. (3) Only 500ml water: thick broth coats, never drowns.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
