from PIL import Image

from tp_2.core.DonneeEditeur import DonneeEditeur
from tp_2.core.Exception.ImageException import ImageException
from tp_2.core.Filtres.Filtre import Filtre


class Apercu:
    """Gere l'apercu de l'image
    Attributes:
        _donnee_editeur: les donnees de l'image
        _filtre_apercu: le filtre en apercu
        _liste_filtre_appliquer: liste des filtres appliques

    """

    def __init__(self, donnee_editeur: DonneeEditeur) -> None:
        self._donnee_editeur = donnee_editeur
        self._liste_filtre_appliquer: list[Filtre] = []
        self._filtre_apercu: Filtre | None = None

    @property
    def donnee_editeur(self) -> DonneeEditeur:
        """Les donnees de l'image a mettre en apercu"""
        return self._donnee_editeur

    def previsualiser(self, filtre: Filtre) -> None:
        """Fais previsualiser l'image en modification sans appliquer le filtre en parametre"""
        self._filtre_apercu = filtre

    def confirmer_apercu(self) -> None:
        """Envoie le filtre en apercu a la liste de filtres a appliquer
        Raises:
            ImageException: S'il n'y a pas de filtre en apercu
        """

        if self._filtre_apercu is None:
            raise ImageException(None, "Aucun filtre en apercu")
        else:
            self._liste_filtre_appliquer.append(self._filtre_apercu)
            self._filtre_apercu = None

    def abandonner_apercu(self) -> None:
        """Enleve le filtre en apercu"""
        self._filtre_apercu = None

    @property
    def image_modifiee(self) -> Image.Image:
        """Retourne l'image modifier avec les filtres confirmes"""

        image_modifiee = self._donnee_editeur.image_originel.copy()
        liste_filtres = self._liste_filtre_appliquer

        for filtre in liste_filtres:
            image_modifiee = filtre.appliquer(image_modifiee)
        return image_modifiee

    @property
    def image_en_apercu(self) -> Image.Image:
        """Retourne l'image en apercu"""
        image_affichee = self.image_modifiee
        if self._filtre_apercu is not None:
            image_affichee = self._filtre_apercu.appliquer(image_affichee)
        return image_affichee

    def annuler_derniere_modification(self) -> None:
        """Annule la derniere modification en cours ou confirmer
        Raises:
            ImageException si aucun filtre n'a ete applique
        """
        if self._filtre_apercu is not None:
            self._filtre_apercu = None
        if not self._liste_filtre_appliquer:
            raise ImageException(None, "Aucun filtres appliques")
        self._liste_filtre_appliquer.pop()

    def restaurer(self) -> None:
        """Annule toute les derniere modification en cours ou confirmer """
        self._filtre_apercu = None
        self._liste_filtre_appliquer = []
