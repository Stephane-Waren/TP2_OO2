from pathlib import Path

from PIL import Image

from tp_2.core.FormatImage import FormatImage
from tp_2.core.DonneeEditeur import DonneeEditeur
from tp_2.core.Exception.ImageException import ImageException


class GestionnaireImage:

    def __init__(self) -> None:
        self._donneeEditeur: DonneeEditeur | None = None

    @property
    def donneeEditeur(self) -> DonneeEditeur:
        return self._donneeEditeur

    def charger(self, chemin_fichier: Path | str) -> DonneeEditeur:
        chemin = Path(chemin_fichier)

        try:
            with Image.open(chemin) as img:
                format = img.format
                image = img.copy()

        except FileNotFoundError:
            raise ImageException(chemin, "Le fichier n'existe pas")

        except OSError as erreur:
            raise ImageException(chemin, f"La lecture est impossible ! {erreur}")

        for format_image in FormatImage:
            if format == format_image.name:
                self._donneeEditeur = DonneeEditeur(image, chemin, format)
                return self._donneeEditeur

        raise ImageException(chemin, f"Le format de fichier {format} n'est pas pris en charge")

    def enregistrer(self):
        pass

    def enregistrer_sous(self):
        pass
