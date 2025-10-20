# recipes.py

def create_recipe_v2(title, persons, *ingredients, **tags):
    # Vérifications
    if not isinstance(title, str) or len(title) > 50:
        raise ValueError("Le titre doit être une chaîne de caractères de 50 caractères maximum.")
    if not isinstance(persons, int) or persons <= 0 or persons > 20:
        raise ValueError("Le nombre de personnes doit être un entier positif inférieur ou égal à 20.")
    if not ingredients:
        raise ValueError("La liste des ingrédients ne peut pas être vide.")

    # Construction du dictionnaire
    recipe = {
        'title': title,
        'persons': persons,
        'ingredients': ingredients,
        'tags': tags
    }

    return recipe

