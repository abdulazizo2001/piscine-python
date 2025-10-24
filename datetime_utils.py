from datetime import datetime

ENGLISH_DAYS = [
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"
]

ENGLISH_MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

def parse_date(date_str):
    return datetime.strptime(date_str, "%d/%m/%Y").date()

def format_date_with_day(date_obj):
    day_name = ENGLISH_DAYS[date_obj.weekday()]
    month_name = ENGLISH_MONTHS[date_obj.month - 1]
    return f"{day_name} {date_obj.day:02d} {month_name} {date_obj.year}"
