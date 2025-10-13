def sort_recipes(recipes, by):
    if by not in ("title", "persons"):
        raise ValueError("Invalid sort key. Use 'title' or 'persons'.")

    return sorted(recipes, key=lambda recipe: recipe[by])
