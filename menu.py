import datetime as dt

def build_menu(recipes, start_date):
    """
    Crée une liste de tuples (date, titre de recette) à partir d'une liste de recettes
    et d'une date de début.
    """
    menu_list = []
    for i, recipe in enumerate(recipes):
        current_date = start_date + dt.timedelta(days=i)
        menu_list.append((current_date, recipe['title']))
    return menu_list

def write_menu(filename, lines):
    """
    Écrit les lignes du menu dans un fichier texte.
    """
    with open(filename, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
