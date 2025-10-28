def sort_list(recipes: list[dict]) -> list[dict]:
    """Trie la liste de recettes par titre"""
    return sorted(recipes, key=lambda r: r["title"].lower())
