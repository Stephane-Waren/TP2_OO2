from pathlib import Path


class ImageException(Exception):
    def __init__(self,chemin_fichier : Path, message : Path|str):
        self.chemin_fichier = chemin_fichier
        super().__init__(message)