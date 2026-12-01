import json
with open("recettes.json", encoding="utf-8") as f:
    recettes = json.load(f)
for r in sorted(recettes, key=lambda x: x["nom"]):
    print(r["nom"])
