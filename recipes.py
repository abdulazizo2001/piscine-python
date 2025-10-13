def create_recipe(title, persons, ingredients):
    # Vérifier la longueur du titre
    if len(title) > 150:
        raise ValueError("Title is too long")

    # Vérifier le nombre de personnes
    if persons <= 0 or persons > 50:
        raise ValueError("Invalid persons number")

    # Vérifier que la liste d'ingrédients n'est pas vide
    if not ingredients:
        raise ValueError("This recipe has no ingredients")

    # Si tout est correct, retourner le dictionnaire
    return {
        "title": title,
        "persons": persons,
        "ingredients": ingredients
    }
