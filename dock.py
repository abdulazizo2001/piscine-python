# dock.py
from typing import List, Union
from fleet import Fleet
from base_spaceships import Spaceship

class SpaceDock:
    def __init__(self) -> None:
        self.fleets: dict[str, Fleet] = {'default': Fleet('default', [])}

    def __getitem__(self, name: str) -> Fleet:
        if name not in self.fleets:
            self.fleets[name] = Fleet(name, [])
        return self.fleets[name]

    def __setitem__(self, name: str, ships: Union[List[Spaceship], tuple]):
        if name in self.fleets:
            return
        if not isinstance(ships, (list, tuple)):
            raise TypeError("Value must be a list or tuple of Spaceship instances")
        for s in ships:
            if not isinstance(s, Spaceship):
                raise TypeError("All items must be Spaceship instances")
        self.fleets[name] = Fleet(name, list(ships))

    def __delitem__(self, name: str):
        if name not in self.fleets:
            raise ValueError("Fleet does not exist")
        del self.fleets[name]

    def __str__(self) -> str:
        return ", ".join(f"{name}: {len(fleet.ships)} ships" for name, fleet in self.fleets.items())
