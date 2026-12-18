from pathlib import Path


class ImageException(Exception):
    """Leve les exceptions sur l'image
    Attributes:
        chemin_fichier: l'image du fichier
    """
    def __init__(self,chemin_fichier : Path | None, message : Path|str) -> None:
        self.chemin_fichier = chemin_fichier
        super().__init__(message)