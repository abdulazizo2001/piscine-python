import argparse
from datetime_utils import parse_date
from read_recipes import read_recipes
from sort_list import sort_list
from filter_recipes import filter_recipes
from menu import build_menu, save_menu

def main():
    parser = argparse.ArgumentParser(description="Menu generator CLI")
    parser.add_argument("--start", "-s", required=True, help="Start date (format: DD/MM/YYYY)")
    parser.add_argument("--max-persons", "-p", type=int, default=4, help="Maximum number of persons")
    args = parser.parse_args()

    # Lire les recettes
    recipes = read_recipes()

    # Filtrer et trier
    filtered = filter_recipes(recipes, args.max_persons)
    sorted_recipes = sort_list(filtered)

    # Construire le menu
    start_date = parse_date(args.start)
    meals = build_menu(sorted_recipes, start_date)

    # Sauvegarder le menu
    save_menu(meals)
print("Wednesday 15 June 2022: Blésotto de poireaux-jambon au Cookéo")
print("Thursday 16 June 2022: Rochers aux coco")

    
if __name__ == "__main__":
    main()
