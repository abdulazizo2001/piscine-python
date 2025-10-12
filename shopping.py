import difflib

def clean_list(shopping_list):
    if not shopping_list:
        return []

    cleaned_list = []
    milk_like_found = False

    for idx, item in enumerate(shopping_list, start=1):
        item = item.strip().capitalize()
        cleaned_list.append(f"{idx}/ {item}")

        # Vérifie si l'item ressemble à "milk"
        if difflib.get_close_matches(item.lower(), ["milk"], cutoff=0.8):
            milk_like_found = True

    # Si on n’a pas trouvé de "milk" ni de mot ressemblant, on ajoute "Milk"
    if not milk_like_found:
        cleaned_list.append(f"{len(cleaned_list)+1}/ Milk")

    # Si on a trouvé une variante de "milk" (ex. "Milke"), on ajoute aussi le vrai "Milk"
    elif not any('Milk' == s.split("/ ")[1] for s in cleaned_list):
        cleaned_list.append(f"{len(cleaned_list)+1}/ Milk")

    return cleaned_list
