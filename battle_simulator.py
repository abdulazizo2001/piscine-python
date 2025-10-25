from spaceships import Spaceship

class Simulator:
    @staticmethod
    def _duel_fight(attacker: Spaceship, defender: Spaceship) -> None:
        # Attacker fires first
        attacker.fire_on(defender)

        # If defender is still alive, they retaliate
        if defender.is_alive:
            defender.fire_on(attacker)
