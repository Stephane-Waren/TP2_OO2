from PIL import Image, ImageEnhance

from tp_2.core.exception.limite_exception import LimiteException
from tp_2.core.filtres.filtre import Filtre
from tp_2.core.filtres.type_filtre import TypeFiltre


class Luminosite(Filtre):
    """Modifie la luminosite sur une image
    Attributes:
        intensite (int): Intensite de l'image
    """
    MIN: int = -100
    MAX: int = 100

    def __init__(self, intensite: int) -> None:
        super().__init__(TypeFiltre.LUMINOSITE.value)
        self._intensite: int
        self.intensite = intensite

    @property
    def intensite(self) -> int:
        """Renvoie l'intensite"""
        return self._intensite

    @intensite.setter
    def intensite(self, intensite: int) -> None:
        """Definit L'intensite avec validation
        Args:
            intensite (int): la valeur de l'intensite
        Raises:
            LimiteException pour les valeurs hors limite definit
        """
        if not (self.MIN <= intensite <= self.MAX):
            raise LimiteException(intensite, f"L'intensite doit etre compris entre {self.MIN} et {self.MAX}")
        self._intensite = intensite

    def appliquer(self, image: Image.Image) -> Image.Image:
        """Retourne l'image eclaircit ou assombrit
        Args:
            image (Image.Image): l'image
        Returns:
            L'image avec une certaine luminosite
        """
        enhancer = ImageEnhance.Brightness(image)
        facteur = 1 + self._intensite / 100
        image = enhancer.enhance(facteur)
        return image
