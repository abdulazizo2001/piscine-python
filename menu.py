import datetime as dt

def build_menu(recipes: list[dict], start_date: dt.date) -> list[tuple[dt.date, str]]:
    """Construit le menu à partir des recettes et d'une date de début (une par jour)."""
    return [(start_date + dt.timedelta(days=i), recipe["title"]) for i, recipe in enumerate(recipes)]

def save_menu(meals: list[tuple[dt.date, str]]):
    """Écrit le menu formaté dans menu.txt"""
    with open("menu.txt", "w", encoding="utf-8") as f:
        for date, title in meals:
            f.write(f"{date.strftime('%A %d %B %Y')}: {title}\n")
