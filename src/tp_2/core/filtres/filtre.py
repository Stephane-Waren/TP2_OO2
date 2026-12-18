from abc import ABC, abstractmethod

from PIL import Image


class Filtre(ABC):
    """Classe Abstraite pour les filtres
    Attributes:
        _nom (str): Nom du filtre
    """

    def __init__(self,nom : str)->None:
        self._nom = nom

    @property
    def nom(self)->str:
        """Retourne le nom du filtre"""
        return self._nom

    @abstractmethod
    def appliquer(self, image: Image.Image)-> Image.Image:
        """Applique un Filtre"""
        pass