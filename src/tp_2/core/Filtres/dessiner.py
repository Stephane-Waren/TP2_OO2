from PIL import Image, ImageDraw

from tp_2.core.Filtres.filtre import Filtre
from tp_2.core.Filtres.type_filtre import TypeFiltre


class Dessiner(Filtre):
    """ Prend l'image en aprecu et la donne a la fenetre de dessin puis retourne l'image dessiner
    Attributes:
        image: L'image recu avant modification
    """

    def __init__(self,image: Image.Image) -> None:
        super().__init__(TypeFiltre.DESSINER.value)
        self._image = image.copy()

    def appliquer(self, image: Image.Image) -> Image.Image:
        """Renvoie l'image modifier avec le dessin
        Args:
             image : L'image recu avant la modification
        Returns:
            La copie de l'image modifier
        """
        return self._image.copy()





