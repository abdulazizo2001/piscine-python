import argparse
import datetime_utils
import read_recipes
import sort_list
import filter_recipes
import menu

def main():
    parser = argparse.ArgumentParser(description="Génère un menu à partir de recettes.")
    parser.add_argument('--start', '-s', required=True, help="Date de début au format jj/mm/aaaa")
    parser.add_argument('--max-persons', '-p', type=int, default=4, help="Nombre maximum de personnes (défaut: 4)")
    args = parser.parse_args()

    # 1. Convertir la date
    start_date = datetime_utils.parse_date(args.start)


    # 2. Charger les recettes
    recipes = read_recipes.read_recipes("recipes_data.json")
       
    # 3. Trier par titre
    sorted_recipes = sort_list.sort_recipes(recipes, by="title")

    # 4. Filtrer par nombre de personnes
    filtered_titles = filter_recipes.filter_recipes(sorted_recipes, args.max_persons)
    filtered_recipes = [r for r in sorted_recipes if r['title'] in filtered_titles]

    # 5. Construire le menu
    meals = menu.build_menu(filtered_recipes, start_date)

    # 6. Sauvegarder dans menu.txt
    menu.save_menu(meals)
    
if __name__ == '__main__':
    main()