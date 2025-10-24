import argparse
from datetime import timedelta
from read_recipes import read_recipes
from filter_recipes import filter_by_max_persons
from sort_list import sort_recipes_by_title
from datetime_utils import parse_date, format_date_with_day
from menu import write_menu

def main():
    # 1. Parse arguments
    parser = argparse.ArgumentParser(description="Generate a menu from recipes.")
    parser.add_argument("-s", "--start", required=True, help="Start date in YYYY-MM-DD format")
    parser.add_argument("-p", "--max-persons", type=int, default=4, help="Maximum number of persons (default: 4)")
    args = parser.parse_args()

    # 2. Load recipes
    recipes = read_recipes("recipes_data.json")

    # 3. Filter recipes
    filtered = filter_by_max_persons(recipes, args.max_persons)

    # 4. Sort recipes alphabetically (case-insensitive)
    sorted_recipes = sort_recipes_by_title(filtered)

    # 5. Format menu lines
    start_date = parse_date(args.start)
    menu_lines = []
    for i, recipe in enumerate(sorted_recipes):
        current_date = start_date + timedelta(days=i)
        formatted_date = format_date_with_day(current_date)
        menu_lines.append(f"{formatted_date}: {recipe['title']}")

    # 6. Write to file
    write_menu("menu.txt", menu_lines)

def sort_recipes_by_title(recipes):
    sorted_recipes = sorted(recipes, key=lambda x: x['title'].lower())
    print("Sorted Recipes:", [recipe['title'] for recipe in sorted_recipes])  # Debug print
    return sorted_recipes

def format_date_with_day(date):
    formatted_date = date.strftime("%A %d %B %Y")
    print("Formatted Date:", formatted_date)  # Debug print
    return formatted_date

if __name__ == "__main__":
    main()