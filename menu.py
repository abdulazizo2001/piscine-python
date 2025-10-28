import datetime as dt

def build_menu(recipes: list[dict], start_date: dt.date) -> list[tuple[dt.date, str]]:
    return [(start_date + dt.timedelta(days=i), recipe['title']) for i, recipe in enumerate(recipes)]

#write file
def build_menu(recipes: list[dict], start_date: dt.date) -> list[tuple[dt.date, str]]:
    return [(start_date + dt.timedelta(days=i), recipe['title']) for i, recipe in enumerate(recipes)]

def save_menu(meals: list[tuple[dt.date, str]]):
    with open("menu.txt", "w", encoding="utf-8") as f:
        for date, title in meals:
            line = date.strftime("%A %d %B %Y") + f": {title}\n"
            f.write(line)