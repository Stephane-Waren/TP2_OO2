from pathlib import Path

from PIL import Image, UnidentifiedImageError

from tp_2.core.FormatImage import FormatImage
from tp_2.core.DonneeEditeur import DonneeEditeur
from tp_2.core.Exception.ImageException import ImageException


class GestionnaireImage:

    def __init__(self) -> None:
        self._donneeEditeur: DonneeEditeur | None = None

    @property
    def donneeEditeur(self) -> DonneeEditeur | None:
        return self._donneeEditeur

    def charger(self, chemin_fichier: Path | str) -> DonneeEditeur:
        chemin = Path(chemin_fichier)

        try:
            with Image.open(chemin) as img:
                format_img = img.format
                image = img.copy()

        except FileNotFoundError:
            raise ImageException(chemin, "Le fichier n'existe pas")
        except UnidentifiedImageError:
            raise ImageException(chemin, "Le fichier n'est pas une image")
        except OSError as erreur:
            raise ImageException(chemin, f"La lecture est impossible ! {erreur}")

        for format_image in FormatImage:
            if format_img == format_image.name:
                self._donneeEditeur = DonneeEditeur(image, chemin, format_image)
                return self._donneeEditeur

        raise ImageException(chemin, f"Le format de fichier {format_img} n'est pas pris en charge")

    def enregistrer(self) -> None:

        if self._donneeEditeur is None:
            raise ImageException(None, "Aucune image en cours")

        image = self._donneeEditeur.image
        chemin = self._donneeEditeur.chemin_fichier
        format_img = self._donneeEditeur.format_image
        self._sauvegarder(chemin, image, format_img)

    def enregistrer_sous(self, chemin: Path | str) -> None:

        if self._donneeEditeur is None:
            raise ImageException(None, "Aucune image en cours")
        chemin_final = Path(chemin)
        extension = chemin_final.suffix.lower()
        format_correct : FormatImage | None = None
        for format_image in FormatImage:
            if extension in format_image.value:
                format_correct =  format_image

        if format_correct is None:
            raise ImageException(chemin_final, f"L'extension {extension} n'est pas pris en charge")
        image = self._donneeEditeur.image
        self._sauvegarder(chemin_final, image, format_correct)




    @staticmethod
    def _sauvegarder(chemin: Path, image: Image.Image, format_img: FormatImage) -> None:
        if format_img == FormatImage.JPEG:
            image = image.convert('RGB')

        chemin_final = Path(chemin)

        try:
            image.save(chemin_final, format=format_img.name)
        except OSError as erreur:
            raise ImageException(chemin_final, f"La sauvegarde est impossible ! {erreur}")
