import json
def get_recipes(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        return json.load(file)
        return data
