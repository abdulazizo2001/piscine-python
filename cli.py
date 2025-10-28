import argparse
from datetime_utils import parse_time
from read_recipes import get_recipes
from sort_list import sort_recipes
from filter_recipes import filter_recipes
from menu import build_menu, save_menu

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", "-s", required=True)
    parser.add_argument("--max-persons", "-p", type=int, default=4)
    args = parser.parse_args()

    recipes = get_recipes("recipes_data.json")
    recipes_sorted = sort_recipes(recipes, by="title")

    allowed_titles = set(filter_recipes(recipes_sorted, args.max_persons))
    recipes_kept = [r for r in recipes_sorted if r["title"] in allowed_titles]

    start_date = parse_time(args.start).date()
    meals = build_menu(recipes_kept, start_date)
    save_menu(meals)
print("Menu généré et sauvegardé avec succès !")

if __name__ == "__main__":
    main()
