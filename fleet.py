from base_spaceships import Spaceship

class Fleet:
    def __init__(self, name: str, ships: list[Spaceship]):
        self.name = name
        self.ships = ships

    def __len__(self):
        """Permet d’utiliser len(fleet) pour obtenir le nombre de vaisseaux."""
        return len(self.ships)

    def __add__(self, other):
        """Permet d’ajouter un vaisseau ou une liste de vaisseaux avec +"""
        if isinstance(other, Spaceship):
            # Ajouter un seul vaisseau
            self.ships.append(other)
        elif isinstance(other, list):
            # Ajouter une liste de vaisseaux
            for ship in other:
                if isinstance(ship, Spaceship):
                    self.ships.append(ship)
                else:
                    raise TypeError("Tous les éléments doivent être des instances de Spaceship")
        else:
            raise TypeError("Vous ne pouvez ajouter qu’un Spaceship ou une liste de Spaceship")

        # Retourne la flotte modifiée pour permettre le chaînage
        return self
