from PIL import ImageEnhance, Image

from tp_2.core.exception.limite_exception import LimiteException
from tp_2.core.filtres.filtre import Filtre
from tp_2.core.filtres.type_filtre import TypeFiltre


class Contraste(Filtre):
    """Modifie le contraste  sur une image
      Attributes:
          _contraste (int): Intensite de l'image
      """
    MIN: int = -100
    MAX: int = 100

    def __init__(self, contraste: int):
        super().__init__(TypeFiltre.CONTRASTE.value)
        self._contraste: int
        self.contraste = contraste

    @property
    def contraste(self) -> int:
        """Renvoie l'intensite"""
        return self._contraste

    @contraste.setter
    def contraste(self, valeur: int) -> None:
        """Definit Le contraste avec validation
        Args:
            valeur (int): la valeur du contraste
        Raises:
            LimiteException pour les valeurs hors limite definit
        """
        if not (self.MIN <= valeur <= self.MAX):
            raise LimiteException(self._contraste, f"Le contraste doit  etre compris entre {self.MIN} et {self.MAX}")
        self._contraste = valeur

    def appliquer(self, image: Image.Image) -> Image.Image:
        """Retourne l'image avec un certains contraste
        Args:
            image (Image.Image): l'image
        Returns:
            L'image avec une certains contraste
        """
        enhancer = ImageEnhance.Contrast(image)
        facteur = 1 + self._contraste / 100
        image = enhancer.enhance(facteur)
        return image
