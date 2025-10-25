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

        :param damage: (int) quantité de dégâts à infliger
        :raises ValueError: si damage est négatif
        """
        if damage < 0:
            raise ValueError("Damage cannot be negative")

        self.defense = max(0, self.defense - damage)
        if self.defense == 0:
            self.is_alive = False


class Battleship(Spaceship):
    """Un vaisseau de type Battleship, hérite de Spaceship sans modification supplémentaire."""
    pass


class Fighter(Spaceship):
    """Un vaisseau de type Fighter, hérite de Spaceship sans modification supplémentaire."""
    pass
