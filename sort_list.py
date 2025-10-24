def sort_recipes(recipes, by):
    if by not in ("title", "persons"):
        raise ValueError("Invalid sort key. Use 'title' or 'persons'.")
    return sorted(recipes, key=lambda recipe: recipe[by].lower() if by == "title" else recipe[by])

def sort_recipes_by_title(recipes):
    return sort_recipes(recipes, "title")
