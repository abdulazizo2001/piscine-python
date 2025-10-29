import os
import pickle
from dock import SpaceDock

class SpaceDockFileRepository:
    def __init__(self, filename: str):
        self.filename = filename

    def save(self, dock: SpaceDock) -> None:
        with open(self.filename, 'wb') as f:
            pickle.dump(dock, f)

    def load(self) -> SpaceDock:
        if os.path.exists(self.filename):
            with open(self.filename, 'rb') as f:
                return pickle.load(f)
        return SpaceDock()
