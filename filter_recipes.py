def filter_recipes(recipes, max_persons):
    # logique ici
    return [r['title'] for r in recipes if r['persons'] <= max_persons]
