# recipes.py

def create_recipe_v2(title, persons, *ingredients, **tags):
    # Vérifications
    if not isinstance(title, str) or len(title) > 50:
        raise ValueError("title is too long")
    if not isinstance(persons, int) or persons <= 0 or persons > 20:
        raise ValueError("invalid persons number")
    if not ingredients:
        raise ValueError("this recipe has no ingredients")

    # Construction du dictionnaire
    recipe = {
        'title': title,
        'persons': persons,
        'ingredients': ingredients,
        'tags': tags
    }

    return recipe