from base_spaceships import Fighter, Battleship

class Interceptor(Fighter):
    metal_cost = 1000
    crystal_cost = 500

class Bomber(Fighter):
    metal_cost = 2000
    crystal_cost = 1000

class Destroyer(Battleship):
    metal_cost = 3000
    crystal_cost = 1500

class Cruiser(Battleship):
    metal_cost = 4000
    crystal_cost = 2000

class Frigate(Battleship):
    metal_cost = 5000
    crystal_cost = 2500
