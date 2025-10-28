# test_spaceships.py
import pytest
from spaceships import Interceptor, Bomber, Cruiser, Frigate, Destroyer
from base_spaceships import Fighter, Battleship

def test_interceptor_bonus_vs_fighter():
    interceptor = Interceptor()
    enemy = Fighter(attack=50, defense=500)
    interceptor.fire_on(enemy)
    # bonus vs Fighter => dégâts doublés
    assert enemy.defense == 500 - interceptor.attack * 2

def test_bomber_bonus_vs_battleship():
    bomber = Bomber()
    enemy = Battleship(attack=100, defense=1000)
    bomber.fire_on(enemy)
    # bonus vs Battleship => dégâts doublés
    assert enemy.defense == 1000 - bomber.attack * 2

def test_cruiser_normal_attack():
    cruiser = Cruiser()
    enemy = Battleship(attack=100, defense=1000)
    cruiser.fire_on(enemy)
    # pas de bonus => dégâts normaux
    assert enemy.defense == 1000 - cruiser.attack

def test_frigate_bonus_vs_fighter():
    frigate = Frigate()
    enemy = Fighter(attack=100, defense=500)
    frigate.fire_on(enemy)
    # bonus vs Fighter => dégâts doublés
    assert enemy.defense == 500 - frigate.attack * 2

def test_destroyer_bonus_vs_battleship():
    destroyer = Destroyer()
    enemy = Battleship(attack=100, defense=2000)
    destroyer.fire_on(enemy)
    # bonus vs Battleship => dégâts doublés
    assert enemy.defense == 2000 - destroyer.attack * 2
