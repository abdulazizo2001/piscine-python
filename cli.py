# cli.py
import argparse
import json
from datetime import datetime, timedelta

# --- Fonctions utilitaires ---
def read_recipes(filename="recipes_data.json"):
    """Charge les recettes depuis le fichier JSON"""
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

def filter_recipes(recipes, max_persons):
    """Garde uniquement les recettes pour un nombre de personnes ≤ max_persons"""
    return [r for r in recipes if r["persons"] <= max_persons]

def sort_recipes(recipes):
    """Trie les recettes par titre (ordre alphabétique)"""
    return sorted(recipes, key=lambda r: r["title"].lower())

def create_menu(recipes, start_date):
    """Crée un menu avec date et titre de recette"""
    menu_lines = []
    for i, recipe in enumerate(recipes):
        date = start_date + timedelta(days=i)
        date_str = date.strftime("%A %d %B %Y")
        menu_lines.append(f"{date_str}: {recipe['title']}")
    return "\n".join(menu_lines)

def write_menu_to_file(menu_text, filename="menu.txt"):
    """Écrit le menu dans un fichier texte"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(menu_text)

# --- Programme principal ---
def main():
    parser = argparse.ArgumentParser(description="Outil CLI pour générer un menu de recettes")
    parser.add_argument("--start", "-s", required=True, help="Date de début au format JJ/MM/AAAA")
    parser.add_argument("--max-persons", "-p", type=int, default=4, help="Nombre maximum de personnes (défaut : 4)")
    args = parser.parse_args()

    # Conversion de la date
    try:
        start_date = datetime.strptime(args.start, "%d/%m/%Y")
    except ValueError:
        print("⚠️ Format de date invalide. Utilisez JJ/MM/AAAA (ex: 15/06/2022)")
        return

    # Lecture, tri et filtrage
    recipes = read_recipes()
    recipes = sort_recipes(recipes)
    recipes = filter_recipes(recipes, args.max_persons)

    # Création du menu
    menu_text = create_menu(recipes, start_date)
    write_menu_to_file(menu_text)

    print("✅ Menu généré dans menu.txt")

if __name__ == "__main__":
    main()
