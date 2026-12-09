from PIL import Image, ImageOps

from tp_2.core.Filtres.Filtre import Filtre
from tp_2.core.Filtres.TypeFiltre import TypeFiltre


class EffetMiroir(Filtre):
    """Applique un effet miroir a l'image
    Attributes:
        est_en_vertical (bool): specifie le sens de l'image
    """

    def __init__(self, est_en_vertical: bool = False) -> None:
        super().__init__(TypeFiltre.EFFET_MIROIR.value)
        self._est_en_vertical = est_en_vertical

    def appliquer(self, image: Image.Image) -> Image.Image:
        """Applique un effet miroir a l'image
        Args:
            image (Image.Image): l'image
        Returns:
            L'image inverser en sens horizontale ou vertical
        """

        if self._est_en_vertical:
            image = ImageOps.mirror(image)
            self._est_en_vertical = False
        else:
            image = ImageOps.flip(image)
            self._est_en_vertical = False
        return image
