def filter_recipes(recipes: list[dict], max_persons: int) -> list[str]:
    return [r['title'] for r in recipes if r['persons'] < max_persons]
