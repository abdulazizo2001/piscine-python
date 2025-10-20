def create_recipe_v2(title: str, persons: int, *ingredients: str, **tags: dict) -> dict:
    recipe =  {

        "title": title,
        "persons": persons,
        "ingredients": ingredients,
        "tags":tags
         }
    return recipe
    
