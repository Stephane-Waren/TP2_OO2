from pathlib import Path

from PIL import Image

from tp_2.core.FormatImage import FormatImage


class DonneeEditeur :

    def __init__(self, image : Image, chemin_fichier : Path, format : FormatImage) :
        self.image = image
        self.chemin_fichier = chemin_fichier
        self.format = format

    def confirmer_apercu(self):
        pass

    def previsualiser_filtre(self):
        pass
