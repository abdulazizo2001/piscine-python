def filter_by_max_persons(recipes: list[dict], max_persons: int) -> list[dict]:
    return [r for r in recipes if r['persons'] <= max_persons]
