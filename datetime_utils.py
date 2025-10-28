from datetime import datetime

def parse_date(date_str: str):
    """Convertit une date JJ/MM/AAAA en objet datetime.date"""
    return datetime.strptime(date_str, "%d/%m/%Y").date()
