import pickle
import os
from dock import SpaceDock

class SpaceDockFileRepository:
    def __init__(self, filename: str):
        self.filename = filename

    def load(self) -> SpaceDock:
        """Charge le SpaceDock depuis un fichier pickle. Si le fichier n'existe pas, retourne un dock vide."""
        if os.path.exists(self.filename):
            with open(self.filename, "rb") as f:
                return pickle.load(f)
        return SpaceDock()

    def save(self, dock: SpaceDock):
        """Sauvegarde le SpaceDock dans un fichier pickle."""
        with open(self.filename, "wb") as f:
            pickle.dump(dock, f)
