from pathlib import Path

import pytest
from PIL import Image

from tp_2.core.apercu import Apercu
from tp_2.core.Exception.image_exception import ImageException
from tp_2.core.formats_image import FormatImage
from tp_2.core.gestionnaire_image import GestionnaireImage


@pytest.fixture
def gestionnaire_image() -> GestionnaireImage:
    """Retourne un gestionnaire image
    :returns: un gestionnaire image
    """
    return GestionnaireImage()


@pytest.fixture
def chemin_valide() -> Path:
    """Retourne un chemin valide
    :returns: un chemin valide
    """
    return Path(__file__).parent / "imageTest/imageTest.jpg"


@pytest.fixture
def chemin_invalide() -> Path:
    """Retourne un chemin invalide
    :returns: un chemin invalide"""
    return Path(__file__).parent / "imageTest/ImageTest_Format_invalide.avif"


@pytest.fixture
def apercu_valide(gestionnaire_image: GestionnaireImage, chemin_valide: Path) -> Apercu | None:
    """Retourne un apercu image
    :arg gestionnaire_image: un gestionnaire d'image
    :arg chemin_valide: un chemin valide
    :returns: un apercu image"""
    return gestionnaire_image.charger(chemin_valide)


@pytest.mark.parametrize("format_image", [
    FormatImage.PNG.value,
    FormatImage.WEBP.value,
    FormatImage.JPEG.value
])
def test_charger_image_avec_format_valide(gestionnaire_image: GestionnaireImage, chemin_valide: Path, format_image : FormatImage
                                          ) -> None:
    """Teste les formats accepter en creant de vrai image temporaire avec les formats accepeter
    :arg gestionnaire_image: un gestionnaire d'image
    arg chemin_valide: un chemin valide
    """
    for format_image in FormatImage:
        nom = chemin_valide.with_suffix(format_image.value[0]).name
        chemin = Path(__file__).parent / nom
        with Image.open(chemin_valide) as img:
            img.save(chemin, format=format_image.name)

        apercu = gestionnaire_image.charger(chemin)

        assert isinstance(apercu, Apercu)
        assert apercu.donnee_editeur.format_image == format_image


def test_charger_image_avec_format_invalide(gestionnaire_image: GestionnaireImage, chemin_invalide: Path) -> None:
    """Teste que les formats non pris en charge ne peuvent pas etre importer
    :arg gestionnaire_image: un gestionnaire d'image
    :arg chemin_invalide: un chemin invalide
    """

    with pytest.raises(ImageException, match="Le format de fichier AVIF n'est pas pris en charge"):
        gestionnaire_image.charger(chemin_invalide)


@pytest.mark.parametrize("nom_image", [
    "FormatImage.PNG.value",
    "test2",
    "test4.gif",
    "test.avif"
])
def test_enregistrer_sous_avec_format_non_pris_en_charge(gestionnaire_image: GestionnaireImage, apercu_valide: Apercu,
                                                         nom_image: str) -> None:
    """Teste que les fichiers avec le mauvais format ne sont pas enregistrer
    :arg gestionnaire_image: un gestionnaire d'image
    :arg apercu_valide: un chemin invalide
    """

    chemin = Path(__file__).parent / nom_image
    with pytest.raises(ImageException, match=f"L'extension {chemin.suffix} n'est pas pris en charge"):
        gestionnaire_image.enregistrer_sous(chemin)


def test_charger_un_fichier_qui_nest_pas_une_image(gestionnaire_image: GestionnaireImage) -> None:
    """Teste qu'on ne peut pas importer des fichiers qui ne sont pas des images par exemple un .txt
    :arg gestionnaire_image: un gestionnaire d'image
    """
    chemin = Path(__file__).parent / "imageTest/test.txt"

    with pytest.raises(ImageException, match="Le fichier n'est pas une image"):
        gestionnaire_image.charger(chemin)


def test_charger_un_fichier_qui_existe_pas(gestionnaire_image: GestionnaireImage) -> None:
    """Teste qu'on ne peut pas importer des fichiers qui n'existe pas
    :arg gestionnaire_image: un gestionnaire d'image
    """
    chemin = Path(__file__).parent / "imageTest/test"

    with pytest.raises(ImageException, match="Le fichier n'existe pas"):
        gestionnaire_image.charger(chemin)


def test_enregistrer_sans_image(gestionnaire_image: GestionnaireImage) -> None:
    """Teste qu'on ne peut pas enregistrer sans image.
    :arg gestionnaire_image: un gestionnaire d'image"""
    with pytest.raises(ImageException, match="Aucune image en cours"):
        gestionnaire_image.enregistrer()

# J'ai juste tester quelques cas qui me venait naturellement en tete , peut etre qu'il ya d'autres cas de figures.
