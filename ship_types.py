def get_ship_class_by_name(name: str):
    ships = {
        "interceptor": Interceptor,  # à remplacer par tes classes de navires
        "bomber": Bomber,
        "destroyer": Destroyer,
        "cruiser": Cruiser,
        "frigate": Frigate,
    }
    key = name.lower()
    if key in ships:
        return ships[key]
    raise ValueError(f"Unknown ship type: {name}")
