import json

def read_recipes(filename="recipes_data.json"):
    """Lit le fichier JSON contenant les recettes"""
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)
