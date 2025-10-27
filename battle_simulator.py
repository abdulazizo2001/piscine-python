# battle_simulator.py
import random
from base_spaceships import Spaceship
from fleet import Fleet

class Simulator:
    def __init__(self, attackers: Fleet, defenders: Fleet):
        self.attackers = attackers
        self.defenders = defenders

    @staticmethod
    def _duel_fight(attacker: Spaceship, defender: Spaceship) -> None:
        attacker.fire_on(defender)
        if getattr(defender, "is_alive", False):
            defender.fire_on(attacker)

    def _simulate_fight(self, attackers: list[Spaceship], defenders: list[Spaceship]) -> None:
        if not attackers or not defenders:
            return
        for attacker in attackers:
            if not getattr(attacker, "is_alive", False):
                continue
            if not any(getattr(d, "is_alive", False) for d in defenders):
                break
            # Tirer toujours dans la liste d'origine jusqu'à une cible vivante
            while True:
                target = random.choice(defenders)
                if getattr(target, "is_alive", False):
                    break
            self._duel_fight(attacker, target)

    def fight(self) -> None:
        # Étape 1 : Battleships (attaquants) vs Battleships (défenseurs)
        self._simulate_fight(self.attackers.get_alive_battleships(),
                             self.defenders.get_alive_battleships())

        # Étape 2 : Fighters (attaquants) vs Fighters (défenseurs)
        self._simulate_fight(self.attackers.get_alive_fighters(),
                             self.defenders.get_alive_fighters())

        # Étape 3 : Tous les survivants (attaquants) vs Tous les survivants (défenseurs)
        self._simulate_fight(self.attackers.get_all_alive_ships(),
                             self.defenders.get_all_alive_ships())

    def get_report(self) -> dict:
        return {
            self.attackers.name: self.attackers.get_report(),
            self.defenders.name: self.defenders.get_report(),
        }
