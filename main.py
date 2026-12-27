from pathlib import Path

recipe = "Whisk 200g flour, 2 tsp baking powder and a pinch of salt; fold in 300ml milk, 1 egg and melted butter, rest 5 minutes, fry ladles till bubbles pop, flip once, drown in maple syrup."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(recipe.strip() + "\n")
