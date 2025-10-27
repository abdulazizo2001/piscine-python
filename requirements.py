from dataclasses import dataclass

@dataclass(frozen=True)
class Requirements:
    metal: int
    crystal: int
