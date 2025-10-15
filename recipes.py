def create_recipe_v2(title: str, persons: int, *ingredients: str, **tags: dict) -> dict:
    # Vérifications
    if len(title) > 50:
        raise ValueError("Le titre est trop long (50 caractères max).")
    if persons <= 0 or persons > 50:
        raise ValueError("Le nombre de personnes doit être entre 1 et 50.")
    if not ingredients:
        raise ValueError("La liste des ingrédients ne peut pas être vide.")

    # Création du dictionnaire
    return {
        "title": title,
        "persons": persons,
        "ingredients": ingredients,
        "tags": tags
    }
