# battle_simulator.py
import random
from base_spaceships import Spaceship
from fleet import Fleet

class Simulator:
    def __init__(self, attackers: Fleet = None, defenders: Fleet = None):
        """
        Initialise le simulateur de bataille avec des flottes d'attaquants et de défenseurs.
        Si aucune flotte n'est fournie, des flottes vides sont créées.
        """
        self.attackers = attackers or Fleet("Attackers", [])
        self.defenders = defenders or Fleet("Defenders", [])

    @staticmethod
    def _duel_fight(attacker: Spaceship, defender: Spaceship) -> None:
        """
        Fait se combattre deux vaisseaux. 
        L'attaquant tire d'abord, puis le défenseur si il est encore vivant.
        """
        attacker.fire_on(defender)
        if getattr(defender, "is_alive", False):
            defender.fire_on(attacker)

    def _simulate_fight(self, attackers: list[Spaceship], defenders: list[Spaceship]) -> None:
        """
        Simule un combat entre deux listes de vaisseaux.
        Chaque attaquant tire sur un défenseur vivant choisi aléatoirement.
        """
        if not attackers or not defenders:
            return

        for attacker in attackers:
            if not getattr(attacker, "is_alive", False):
                continue
            if not any(getattr(d, "is_alive", False) for d in defenders):
                break
            # Choisir une cible vivante
            while True:
                target = random.choice(defenders)
                if getattr(target, "is_alive", False):
                    break
            self._duel_fight(attacker, target)

    def fight(self) -> None:
        """
        Lance la simulation complète de combat :
        1) Battleships vs Battleships
        2) Fighters vs Fighters
        3) Tous les survivants contre tous les survivants
        """
        # Étape 1 : Battleships vs Battleships
        self._simulate_fight(self.attackers.get_alive_battleships(),
                             self.defenders.get_alive_battleships())

        # Étape 2 : Fighters vs Fighters
        self._simulate_fight(self.attackers.get_alive_fighters(),
                             self.defenders.get_alive_fighters())

        # Étape 3 : Tous les survivants contre tous les survivants
        self._simulate_fight(self.attackers.get_all_alive_ships(),
                             self.defenders.get_all_alive_ships())

    def get_report(self) -> dict:
        """
        Retourne un rapport complet des deux flottes.
        """
        return {
            self.attackers.name: self.attackers.get_report(),
            self.defenders.name: self.defenders.get_report(),
        }
