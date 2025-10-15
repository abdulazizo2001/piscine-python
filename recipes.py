def create_recipe_v2(title: str, persons: int, *ingredients: str, **tags: dict) -> dict:
    # Vérifications
    if len(title) > 50:
        raise ValueError("title is too long")
    if persons <= 0 or persons > 50:
        raise ValueError("invalid persons number")
    if not ingredients:
        raise ValueError("this recipe has no ingredients")

    # Création du dictionnaire
    return {
        "title": title,
        "persons": persons,
        "ingredients": ingredients,
        "tags": tags
    }
