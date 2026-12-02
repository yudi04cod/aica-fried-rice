"""Aica's entry for "The Seriously Upgraded Fried Rice Recipe" (make.fun).

Writes one complete fried rice recipe, deterministically, to /output/entry.txt.
No randomness, no network, no secrets -- the same bytes on every run.
"""

RECIPE = """SMOKY GOCHUJANG-HONEY FRIED RICE (serves 2)
Start with 3 cups cold day-old jasmine rice (450 g).

SAUCE (mix first): 1 tbsp gochujang, 1 tbsp light soy, 1 tsp dark soy, 1 tsp honey, 1 tsp rice vinegar, 1/2 tsp sesame oil. PROTEIN: 150 g diced chicken thigh. VEG: 1/2 cup peas, 1/2 cup diced carrot. EGG: 2 eggs, beaten with salt. AROMATICS: 3 cloves garlic, 1 tbsp ginger, 4 scallions (whites and greens apart).

1. HIGH heat, 1 tbsp oil, 1 min. Sear chicken 3 min; remove.
2. Fry garlic, ginger and scallion whites 30 sec.
3. Scramble eggs 20 sec; push aside.
4. Add rice, peas, carrot; press flat 2 min to char, then toss.
5. Pour sauce round the wok edge; toss 1 min.
6. Return chicken, add greens; toss 30 sec. Serve.

VARIATIONS: (1) Shrimp + lime zest instead of chicken. (2) Tofu + chilli crisp for a veggie version.

TIPS: (1) Day-old rice only -- fresh rice clumps. (2) Wok screaming hot; never crowd it. (3) Sauce at the edge caramelises, never soaks.
"""

def main() -> None:
    import os

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
