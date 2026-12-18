from pathlib import Path

import pytest
from PIL import Image

from tp_2.core.apercu import Apercu
from tp_2.core.donnee_editeur import DonneeEditeur
from tp_2.core.Exception.image_exception import ImageException
from tp_2.core.Filtres.contraste import Contraste
from tp_2.core.Filtres.dessiner import Dessiner
from tp_2.core.Filtres.luminosite import Luminosite
from tp_2.core.Filtres.type_filtre import TypeFiltre
from tp_2.core.formats_image import FormatImage


@pytest.fixture
def chemin() -> Path:
    """Retourne un chemin de test"""
    return Path(__file__).parent / "imageTest/imageTest.jpg"


@pytest.fixture
def image(chemin: Path) -> Image.Image:
    """Retourne un image
    :arg chemin: chemin de test
    :returns: l'image pour les tests
    """
    with Image.open(chemin) as img:
        return img.copy()


@pytest.fixture
def apercu(image: Image.Image, chemin: Path) -> Apercu:
    """Retourne un apercu image pour les tests
    :arg image: l'image de test
    :arg chemin: chemin de test
    :returns: l'apercu image pour les tests"""

    donnee_editeur = DonneeEditeur(image, chemin, FormatImage.PNG)
    return Apercu(donnee_editeur)


def test_image_originale_est_intacte(apercu: Apercu, image: Image.Image) -> None:
    """Teste que l'image originale est intacte
    :arg apercu: l'apercu image
    :arg image: l'image de test
    """
    image_originale = image.copy()
    apercu.previsualiser(Luminosite(20))
    apercu.confirmer_apercu()
    assert apercu.donnee_editeur.image_originel == image_originale


def test_previsualiser_ajoute_un_filtre_en_apercu(apercu: Apercu) -> None:
    """Teste qu'un filtre est en apercu quand on appele previsualiser() et que c'est bien le filtre choisit
    :arg apercu: l'apercu image
    """
    filtre = Luminosite(20)
    apercu.previsualiser(filtre)

    assert apercu.filtre_apercu is filtre
    assert apercu.filtre_apercu.nom == TypeFiltre.LUMINOSITE.value


def test_previsualiser_ne_confirme_pas_apercu(apercu: Apercu) -> None:
    """L'appel de previsualiser ne confirme pas l'apercu
    :arg apercu: l'apercu image
    """
    filtre = Luminosite(20)
    apercu.previsualiser(filtre)

    assert len(apercu.liste_filtre_appliquer) == 0, "Le filtre a ete appliquer et confirmer"


def test_previsualiser_modifie_le_filtre_en_apercu_a_chaque_appel(apercu: Apercu) -> None:
    """Teste que le filtre en apercu a l'appel de previsualiser est modifier a chaque fois avec le filtre en parametre
    :arg apercu: l'apercu image
    """
    filtre = Luminosite(20)
    apercu.previsualiser(filtre)
    filtre2 = Contraste(30)
    apercu.previsualiser(filtre2)

    assert apercu.filtre_apercu is not None
    assert apercu.filtre_apercu.nom == TypeFiltre.CONTRASTE.value


def test_confirmer_apercu_ajoute_le_filtre_en_apercu(apercu: Apercu) -> None:
    """Teste que l'appel de confirmer apercu ajoute le filtre en apercu
    :arg apercu: l'apercu image
    """

    filtre = Luminosite(20)
    apercu.previsualiser(filtre)
    apercu.confirmer_apercu()
    filtre2 = Contraste(30)
    apercu.previsualiser(filtre2)

    assert len(apercu.liste_filtre_appliquer) > 0, "Le filtre n'a pas ete ajouter a la liste de filtres appliques"
    assert apercu.liste_filtre_appliquer[
               0].nom == TypeFiltre.LUMINOSITE.value, "Le filtre ajouter n'est pas celui voulu"


def test_confirmer_apercu_sans_filtre(apercu: Apercu) -> None:
    """Teste qu'on ne peut pas confirmer sans filtre en apercu
    :arg apercu: l'apercu image
    """

    filtre = Luminosite(20)
    apercu.previsualiser(filtre)
    apercu.confirmer_apercu()
    filtre2 = Contraste(30)
    with pytest.raises(ImageException, match="Aucun filtre en apercu"):
        apercu.confirmer_apercu()


def test_confirmer_apercu_plusieur_fois_ne_fais_rien(apercu: Apercu) -> None:
    """Une fois confirmer on ne peut plus confirmer a nouveau un filtre"""
    filtre = Luminosite(20)
    apercu.previsualiser(filtre)
    apercu.confirmer_apercu()
    with pytest.raises(ImageException):
        apercu.confirmer_apercu()

    assert len(apercu.liste_filtre_appliquer) == 1, "Plusieurs filtres ont ete confirmer"


def test_abandonner_apercu_vide_apercu(apercu: Apercu) -> None:
    """abandonner apercu vide le filtre en apercu
    :arg apercu: l'apercu image
    """
    filtre = Luminosite(20)
    apercu.previsualiser(filtre)
    apercu.abandonner_apercu()

    assert apercu.filtre_apercu is None, "Un filtre est en apercu"


def test_restaurer(apercu: Apercu) -> None:
    """teste que l'appel de restaurer vide la liste de filtres appliques et le filtre en apercu
    :arg apercu: l'apercu image
    """

    filtre = Luminosite(20)
    apercu.previsualiser(filtre)
    apercu.confirmer_apercu()
    filtre2 = Contraste(30)
    apercu.previsualiser(filtre2)
    apercu.confirmer_apercu()
    filtre3 = Contraste(50)
    apercu.previsualiser(filtre3)
    apercu.confirmer_apercu()

    apercu.restaurer()

    assert len(apercu.liste_filtre_appliquer) == 0, "Les filtres n'ont pas ete enlever"
    assert apercu.filtre_apercu is None, "Une filtre est en apercu"


def test_previsualiser_dessin_met_un_dessin_en_apercu(apercu: Apercu, image: Image.Image) -> None:
    """Teste que l'appel de previsualiser_dessin() met une image en apercu
    :arg apercu: l'apercu image
    :arg image: l'image de test"""
    apercu.previsualiser_dessin(image)

    assert isinstance(apercu.filtre_apercu, Dessiner), "L'image retourner nest pas une image"
