import os
import pickle
from dock import SpaceDock

class SpaceDockFileRepository:
    def __init__(self, filename: str):
        self.filename = filename

    def save(self, dock: SpaceDock) -> None:
        try:
            with open(self.filename, 'wb') as f:
                pickle.dump(dock, f)
        except Exception as e:
            raise RuntimeError(f"Failed to save dock: {str(e)}")

    def load(self) -> SpaceDock:
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'rb') as f:
                    return pickle.load(f)
            except Exception as e:
                raise RuntimeError(f"Failed to load dock: {str(e)}")
        return SpaceDock()
