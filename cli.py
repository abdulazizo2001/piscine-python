def main():
    parser = argparse.ArgumentParser(description="Outil CLI pour générer un menu de recettes")
    parser.add_argument("--start", "-s", required=True, help="Date de début (JJ/MM/AAAA)")
    parser.add_argument("--max-persons", "-p", type=int, default=4,
                        help="Nombre max de personnes (défaut 4)")
    args = parser.parse_args()
    
    try:
        start_date = datetime.strptime(args.start, "%d/%m/%Y")
    except ValueError:
        print("⚠️ Format de date invalide. Utilisez JJ/MM/AAAA (ex: 15/06/2022)")
        return
    
    recipes = read_recipes()
    recipes = filter_recipes(recipes, args.max_persons)
    
    # Tri alphabétique avec normalisation correcte
    recipes = sorted(recipes, key=lambda r: r["title"].lower())  # Retire le .lower()
    
    menu_text = create_menu(recipes, start_date)
    write_menu_to_file(menu_text)
    print("✅ Menu généré dans menu.txt")