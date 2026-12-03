from pathlib import Path

from PIL import Image

from tp_2.core.FormatImage import FormatImage


class DonneeEditeur :

    def __init__(self, image : Image.Image, chemin_fichier : Path, format_image : FormatImage) :
        self.image = image
        self.chemin_fichier = chemin_fichier
        self.format_image = format_image

    def confirmer_apercu(self):
        pass

    def previsualiser_filtre(self):
        pass
