from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from tp_2.core.FormatImage import FormatImage


@dataclass(frozen=True)
class DonneeEditeur:
    """Les donnees de l'image pour l'application Editeur d'images"""
    image_originel: Image.Image
    chemin_fichier: Path
    format_image: FormatImage
