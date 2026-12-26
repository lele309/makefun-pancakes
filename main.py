import os

TEXT = "Whisk 250g flour, 2 tsp baking powder, a pinch of salt, 300ml buttermilk and 1 yolk, rest 10 minutes, fold in the whipped white, fry on medium-low until edge bubbles pop, flip once."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
