import argparse
from datetime import timedelta
from read_recipes import read_recipes
from filter_recipes import filter_by_max_persons
from datetime_utils import parse_date, format_date_with_day
from menu import write_menu

def main():
    # 1. Parse arguments
    parser = argparse.ArgumentParser(description="Generate a menu from recipes.")
    parser.add_argument("-s", "--start", required=True, help="Start date in DD/MM/YYYY format")
    parser.add_argument("-p", "--max-persons", type=int, default=4, help="Maximum number of persons (default: 4)")
    args = parser.parse_args()

    # 2. Load recipes
    recipes = read_recipes("recipes_data.json")

    # 3. Filter recipes
    filtered = filter_by_max_persons(recipes, args.max_persons)

    # 4. Format menu lines (no sorting!)
    start_date = parse_date(args.start)
    menu_lines = []
    for i, recipe in enumerate(filtered):
        current_date = start_date + timedelta(days=i)
        formatted_date = format_date_with_day(current_date)
        menu_lines.append(f"{formatted_date}: {recipe['title']}")

    # 5. Write to file
    write_menu("menu.txt", menu_lines)

if __name__ == "__main__":
    main()
