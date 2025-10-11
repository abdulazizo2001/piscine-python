def clean_list(shopping_list):
    if not shopping_list:
        return []

    cleaned_list = []

    for idx, item in enumerate(shopping_list, start=1):  # start=1 pour commencer à 1
        item = item.strip()
        item = item.capitalize()
        item = f"{idx}/ {item}"  # séparateur correct
        cleaned_list.append(item)

    # Vérifier si 'Milk' est déjà présent
    if not any('Milk' in s for s in cleaned_list):
        cleaned_list.append(f"{len(cleaned_list)+1}/ Milk")  # index suivant

    return cleaned_list
