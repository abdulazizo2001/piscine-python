from datetime import datetime

def parse_date(date_str):
    return datetime.strptime(date_str, "%d/%m/%Y").date()

def format_date_with_day(date_obj):
    return date_obj.strftime("%A %d %B %Y")
