import os

TEXT = "Whisk 250g flour, 2 tsp baking powder, salt, 300ml buttermilk and 1 yolk; rest 10 minutes, fold in the whipped white, fry medium-low until bubbles pop at the edges, flip once, serve tall."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
