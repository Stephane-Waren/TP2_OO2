from PIL import Image

from tp_2.core.exception.limite_exception import LimiteException
from tp_2.core.filtres.filtre import Filtre
from tp_2.core.filtres.type_filtre import TypeFiltre


class Rotation(Filtre):
    """ Fais roter l'image d'un certains angle
    Attributes:
        angle_rotation : l'angle de rotation
    """
    LISTE_ANGLE = (90, 180, 270)

    def __init__(self, angle_rotation: int) -> None:
        super().__init__(TypeFiltre.ROTATION.value)
        self._angle_rotation: int
        self.angle_rotation = angle_rotation

    @property
    def angle_rotation(self) -> int:
        """Retourne l'angle
        Returns:L'angle de rotation
        """
        return self._angle_rotation

    @angle_rotation.setter
    def angle_rotation(self, angle: int) -> None:
        """Retourne l'angle avec validation
        Args:
            angle (int): la valeur de l'angle
        Raises:
            LimiteException pour les valeurs hors limite definit
        """
        if angle not in self.LISTE_ANGLE:
            raise LimiteException(angle, f"L'angle {angle} doit etre soit {' ou '.join(map(str, self.LISTE_ANGLE))}")
        self._angle_rotation = angle

    def appliquer(self, image: Image.Image) -> Image.Image:
        """Applique l'image dans un certains angle
        Args:
            image : l'image a modifier
        Returns:
            l'image modifiee
        """
        image = image.rotate(-self._angle_rotation, expand=True)
        return image
