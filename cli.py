import argparse
import json
from datetime import datetime, timedelta
import locale

# Fix locale for day/month names in English
try:
    locale.setlocale(locale.LC_TIME, "en_US.UTF-8")
except locale.Error:
    locale.setlocale(locale.LC_TIME, "C")

def read_recipes(filename="recipes_data.json"):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

def filter_recipes(recipes, max_persons):
    return [r for r in recipes if r["persons"] <= max_persons]

def sort_recipes(recipes):
    return sorted(recipes, key=lambda r: r["title"].lower())

def create_menu(recipes, start_date):
    lines = []
    for i, recipe in enumerate(recipes):
        date = start_date + timedelta(days=i)
        date_str = date.strftime("%A %d %B %Y")
        lines.append(f"{date_str}: {recipe['title']}")
    return "\n".join(lines)

def write_menu_to_file(menu_text, filename="menu.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(menu_text)

def main():
    parser = argparse.ArgumentParser(description="Outil CLI pour générer un menu de recettes")
    parser.add_argument("--start", "-s", required=True, help="Date de début (JJ/MM/AAAA)")
    parser.add_argument("--max-persons", "-p", type=int, default=4, help="Nombre max de personnes (défaut 4)")
    args = parser.parse_args()

    try:
        start_date = datetime.strptime(args.start, "%d/%m/%Y")
    except ValueError:
        print("⚠️ Format de date invalide. Utilisez JJ/MM/AAAA (ex: 15/06/2022)")
        return

    recipes = read_recipes()
    recipes = filter_recipes(recipes, args.max_persons)
    recipes = sort_recipes(recipes)

    menu_text = create_menu(recipes, start_date)
    write_menu_to_file(menu_text)

    print("✅ Menu généré dans menu.txt")

if __name__ == "__main__":
    main()
