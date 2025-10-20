def create_recipe_v2(title: str, persons: int, *ingredients: str, **tags: dict) -> dict:
    return  {

        "title":title,
        "persons":persons,
        "ingredients":ingredients,
        "tags":tags
        ,
    }
    
