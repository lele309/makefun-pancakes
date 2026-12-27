from pathlib import Path

stack_line = "Whisk 250g flour, 2 tsp baking powder, salt, 300ml buttermilk and a yolk; rest 10 minutes, fold in the whipped white, fry until edge bubbles pop, flip once, stack tall."
stack_target = Path("/output/entry.txt")
stack_target.parent.mkdir(parents=True, exist_ok=True)
stack_target.write_text(stack_line.strip(), encoding="utf-8")
