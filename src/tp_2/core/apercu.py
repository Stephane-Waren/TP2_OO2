from PIL import Image

from tp_2.core.donnee_editeur import DonneeEditeur
from tp_2.core.exception.image_exception import ImageException
from tp_2.core.filtres.dessiner import Dessiner
from tp_2.core.filtres.filtre import Filtre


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

    # pour pouvoir acceder a ce filtre a partir de view
    @property
    def filtre_apercu(self) -> Filtre | None:
        """Le filtre de l'image a mettre en apercu"""
        return self._filtre_apercu

    # pour pouvoir acceder a cet attribut a partir de view
    @property
    def liste_filtre_appliquer(self) -> list[Filtre]:
        """Liste des filtres appliques"""
        return self._liste_filtre_appliquer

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
            return
        if not self._liste_filtre_appliquer:
            raise ImageException(None, "Aucun filtres appliques")
        self._liste_filtre_appliquer.pop()

    def restaurer(self) -> None:
        """Annule toute les derniere modification en cours ou confirmer """
        self._filtre_apercu = None
        self._liste_filtre_appliquer = []

    def previsualiser_dessin(self, nouvelle_image: Image.Image) -> None:
        """Remplace l'image en apercu par l'image modifier en ajoutant le filtre dessiner a la liste de filtres appliquer"""
        if self._filtre_apercu is not None:
            raise ImageException(None, "Vous avez un filtre en apercu , veuillez l'appliquer ou l'annuler")
        self.previsualiser(Dessiner(nouvelle_image))
