import os

# Recipe 3-ingredient: chicken thighs, honey, soy sauce
# Trick: cold-pan skin-down 14 min + 90-sec glaze + 5-min skin-up rest
# Payoff: shattering skin, lacquered meat

RECIPE_LINE = "Chicken thighs, honey, soy sauce: skin-down in a cold pan 14 min, flip, glaze 90 sec, rest skin-up 5 min—shattering skin, lacquered meat."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(RECIPE_LINE)
