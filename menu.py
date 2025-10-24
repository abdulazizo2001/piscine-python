import datetime as dt

start_date = dt.datetime.strptime(args.start, "%Y-%m-%d").date()

menu_list = []
for i, recipe in enumerate(recipes_filtered):
    current_date = start_date + dt.timedelta(days=i)
    menu_list.append(f"{current_date} : {recipe['title']}")
