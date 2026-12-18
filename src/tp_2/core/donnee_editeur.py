from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from tp_2.core.formats_image import FormatImage


@dataclass(frozen=True)
class DonneeEditeur:
    """Les donnees de l'image pour l'application Editeur d'images
    Attributes:
        image_originel: l'image originel
        chemin_fichier: le chemin du fichier
        format_image: le  format du fichier
    """
    image_originel: Image.Image
    chemin_fichier: Path
    format_image: FormatImage
