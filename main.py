import os

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 50g water, 150g cold milk, 12g honey, 80g ice.
1. Sift the matcha into a bowl, add the water at 75°C, and whisk briskly in an M motion for 20 seconds until smooth and lightly frothy, then stir in the honey while warm so it dissolves.
2. Put the ice and milk in a glass, then pour the matcha slowly over the ice so it layers on top. Stir before drinking.
Tip: Keep the water at 75°C; hotter water makes matcha bitter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
