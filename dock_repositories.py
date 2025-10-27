import os
import pickle
from dock import SpaceDock

class SpaceDockFileRepository:
    def __init__(self, filename: str):
        self.filename = filename  # nom du fichier pickle pour sauvegarde/chargement

    def save(self, dock: SpaceDock) -> None:
        """Sérialise l'objet SpaceDock dans le fichier pickle"""
        with open(self.filename, 'wb') as f:
            pickle.dump(dock, f)

    def load(self) -> SpaceDock:
        """Charge l'objet SpaceDock depuis le fichier pickle si existant, sinon retourne un nouveau dock"""
        if os.path.exists(self.filename):
            with open(self.filename, 'rb') as f:
                dock = pickle.load(f)
            return dock
        else:
            return SpaceDock()
