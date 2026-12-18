from PIL import Image, ImageOps

from tp_2.core.Filtres.filtre import Filtre
from tp_2.core.Filtres.type_filtre import TypeFiltre


class NoirEtBlanc(Filtre):
    """La classe NoirEtBlanc qui est un filtre"""

    def __init__(self)->None:
        super().__init__(TypeFiltre.NOIR_ET_BLANC.value)

    def appliquer(self, image: Image.Image) -> Image.Image:
        """Retourne une image en noir et blanc
        Args:
            image (Image.Image): l'image qui va recevoir le filtre
        Returns:
            l'image en noir et blanc
        """

        image_transformer = ImageOps.grayscale(image).convert('RGB')
        return image_transformer
