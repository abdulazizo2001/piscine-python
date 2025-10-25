class Spaceship:
    is_alive = True  # ✅ attribut de classe

    def __init__(self, attack=0, defense=0):
        self.attack = attack
        self.defense = defense
