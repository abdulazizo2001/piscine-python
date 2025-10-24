import datetime as dt

def build_menu(recipes, start_date):
    """
    Crée une liste de tuples (date, titre de recette) à partir d'une liste de recettes
    et d'une date de début.
    
    recipes : liste de dictionnaires, chaque dictionnaire doit contenir 'title'
    start_date : datetime.date, date de début du menu
    """
    menu_list = []
    
    for i, recipe in enumerate(recipes):
        current_date = start_date + dt.timedelta(days=i)
        menu_list.append((current_date, recipe['title']))
    
    return menu_list
