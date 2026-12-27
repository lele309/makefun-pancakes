from pathlib import Path

LINE = "Whisk 250g flour, 2 tsp baking powder, salt, 300ml buttermilk and 1 yolk; rest 10 minutes, fold in the whipped white, fry medium-low until bubbles pop at the edges, flip once, serve tall."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
