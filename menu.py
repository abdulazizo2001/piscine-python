import datetime as dt

def build_menu(recipes, start_date):
    
    menu_list = []
    for i, recipe in enumerate(recipes):
        current_date = start_date + dt.timedelta(days=i)
        menu_list.append((current_date, recipe['title']))
    return menu_list
