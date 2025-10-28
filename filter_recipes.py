def filter_recipes(recipes: list[dict], max_persons: int) -> list[dict]:
    """Garde uniquement les recettes dont le nombre de personnes est inférieur ou égal à max_persons"""
    return [r for r in recipes if r["persons"] <= max_persons]
