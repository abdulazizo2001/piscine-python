class Spaceship:
    is_alive = True  # Attribut de classe

    def __init__(self, attack=0, defense=0):
        self.attack = attack
        self.defense = defense

    def take_damages(self, damage):
        """
        Applique des dégâts au vaisseau.

        Réduit la défense du vaisseau du montant donné. La défense ne peut pas descendre en dessous de zéro.
        Si la défense atteint zéro, le vaisseau est considéré comme détruit (is_alive devient False).
        Lève une exception si les dégâts sont négatifs.
        """
        if damage < 0:
            raise ValueError("Damage cannot be negative")

        self.defense = max(0, self.defense - damage)
        if self.defense == 0:
            self.is_alive = False

    def fire_on(self, target):
        """
        Tire sur un autre vaisseau spatial.

        Inflige des dégâts égaux à la valeur d'attaque de ce vaisseau au vaisseau cible.

        :param target: (Spaceship) le vaisseau à attaquer
        """
        target.take_damages(self.attack)


class Battleship(Spaceship):
    """Un vaisseau de type Battleship, hérite de Spaceship sans modification supplémentaire."""
    pass


class Fighter(Spaceship):
    """Un vaisseau de type Fighter, hérite de Spaceship sans modification supplémentaire."""
    pass
