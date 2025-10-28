import os
import pickle
from abc import ABC, abstractmethod
from dock import SpaceDock

# Abstract base class
class SpaceDockRepository(ABC):
    @abstractmethod
    def save(self, dock: SpaceDock) -> None:
        pass

    @abstractmethod
    def load(self) -> SpaceDock:
        pass

# File-based implementation
class SpaceDockFileRepository(SpaceDockRepository):
    def __init__(self, filename: str):
        self.filename = filename

    def save(self, dock: SpaceDock) -> None:
        with open(self.filename, 'wb') as f:
            pickle.dump(dock, f)

    def load(self) -> SpaceDock:
        if os.path.exists(self.filename):
            with open(self.filename, 'rb') as f:
                return pickle.load(f)
        else:
            return SpaceDock()

# In-memory implementation
class SpaceDockInMemoryRepository(SpaceDockRepository):
    _dock: SpaceDock = None

    def save(self, dock: SpaceDock) -> None:
        self._dock = dock

    def load(self) -> SpaceDock:
        return self._dock
