import random
from spaceships import Spaceship

class Simulator:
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
                    # Si l'attaquant meurt, il ne peut plus continuer
                    if not attacker.is_alive:
                        break
