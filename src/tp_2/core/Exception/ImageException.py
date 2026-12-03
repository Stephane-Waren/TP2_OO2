from pathlib import Path


class ImageException(Exception):
    def __init__(self,chemin_fichier : Path | None, message : Path|str):
        self.chemin_fichier = chemin_fichier
        super().__init__(message)