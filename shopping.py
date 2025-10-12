def clean_list(shopping_list):
    if not shopping_list:
        return []

    cleaned_list = []

    for idx, item in enumerate(shopping_list, start=1):
        item = item.strip()
        item = item.capitalize()
        item = f"{idx}/ {item}" 
        cleaned_list.append(item)

    
    if not any('Milk' in s for s in cleaned_list):
        cleaned_list.append(f"{len(cleaned_list)+1}/ Milk")  

    return cleaned_list
