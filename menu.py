# menu.py
from datetime import timedelta

# Jours et mois en français
JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
MOIS = [
    "Janvier", "Février", "Mars", "Avril", "Mai", "Juin",
    "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"
]

def format_menu(recipes, start_date):
    """
    Formate le menu avec les dates et titres des recettes en français.
    
    recipes : liste de dictionnaires de recettes (doit contenir 'title')
    start_date : datetime.date de début du menu
    """
    menu_lines = []
    current_date = start_date

    for recipe in recipes:
        # Formatage : Lundi 28 Octobre 2025 : Titre de la recette
        jour = JOURS[current_date.weekday()]
        mois = MOIS[current_date.month - 1]
        date_str = f"{jour} {current_date.day} {mois} {current_date.year}"
        menu_lines.append(f"{date_str} : {recipe['title']}")
        current_date += timedelta(days=1)  # passer au jour suivant

    return "\n".join(menu_lines)
