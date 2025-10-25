import random
from spaceships import Spaceship
from fleet import Fleet

class Simulator:
    def __init__(self, attacker_fleet: Fleet, defender_fleet: Fleet):
        self.attacker_fleet = attacker_fleet
        self.defender_fleet = defender_fleet

    @staticmethod
    def _duel_fight(attacker: Spaceship, defender: Spaceship) -> None:
        attacker.fire_on(defender)
        if defender.is_alive:
            defender.fire_on(attacker)

    @staticmethod
    def _simulate_fight(attacker_ships: list, defender_ships: list) -> None:
        if not attacker_ships or not defender_ships:
            return

        for attacker in attacker_ships:
            if attacker.is_alive:
                while True:
                    alive_defenders = [ship for ship in defender_ships if ship.is_alive]
                    if not alive_defenders:
                        break
                    target = random.choice(alive_defenders)
                    Simulator._duel_fight(attacker, target)
                    if not attacker.is_alive:
                        break

    def fight(self) -> None:
        Simulator._simulate_fight(self.attacker_fleet.ships, self.defender_fleet.ships)

    def get_report(self) -> dict:
        return {
            self.attacker_fleet.name: self.attacker_fleet.get_report(),
            self.defender_fleet.name: self.defender_fleet.get_report()
        }
