from pathlib import Path

import pytest
from PIL import Image, ImageEnhance

from tp_2.core.exception.limite_exception import LimiteException
from tp_2.core.filtres.contraste import Contraste
from tp_2.core.filtres.effet_miroir import EffetMiroir
from tp_2.core.filtres.luminosite import Luminosite
from tp_2.core.filtres.rotation import Rotation


@pytest.fixture
def chemin() -> Path:
    """
    Le chemin du fichier pour les tests
    :return: Un chemin de l'image de Test
    """
    return Path(__file__).parent / "imageTest/imageTest.jpg"


@pytest.fixture
def image(chemin: Path) -> Image.Image:
    """
    Une image de test
    :arg chemin: Chemin
    :return: Une image
    """
    with Image.open(chemin) as img:
        return img.copy()


def test_filtre_luminosite_et_contraste_valeur_valide() -> None:
    filtre = Luminosite(20)
    filtre1 = Contraste(30)

    assert filtre.intensite == 20
    assert filtre1.contraste == 30


@pytest.mark.parametrize("intensite", [
    -200,
    101,
    500,
    -1000
])
def test_filtre_luminosite_et_contraste_valeur_hors_limite(intensite: int) -> None:
    """
    Teste que les erreurs sur les limites de valeurs sont bien levee
    :param intensite:
    """
    with pytest.raises(LimiteException, match="L'intensite doit etre compris entre -100 et 100"):
        Luminosite(intensite)
        Contraste(intensite)


@pytest.mark.parametrize("intensite_valide", [
    100,
    20,
    -14,
    -100
])
def test_filtre_luminosite_apporte_modification(intensite_valide: int, image: Image.Image) -> None:
    """Teste que le code de Luminosite marche avec les valeurs limite aussi
    :arg intensite_valide:
    :arg image:
    """
    resultat_attendu = ImageEnhance.Brightness(image).enhance(1 + intensite_valide / 100)

    resultat = Luminosite(intensite_valide).appliquer(image)

    assert resultat == resultat_attendu, "L'image ne correspond pas au resultat attendu"


def test_filtre_lumiosite_a_zero_et_(image: Image.Image) -> None:
    """teste que la luminosite a zero ne change pas l'image"""
    resultat_avec_luminosite = Luminosite(0).appliquer(image)
    resultat_avec_contraste = Contraste(0).appliquer(image)

    assert resultat_avec_luminosite.tobytes() == image.tobytes(), "L'image modifier  ne correspond pas a l'image, Leur pixelisation ne sont pas les memes"
    assert resultat_avec_contraste.tobytes() == image.tobytes(), "L'image modifier  ne correspond pas a l'image, Leur pixelisation ne sont pas les memes"


# Je peux suivre le meme cheminement pour mes autres test sur les filtres mais ca ne  ferait
# que tester quelques cas pas vraiment critique


@pytest.mark.parametrize("angles_invalide", [
    120,
    -100,
    360])
def test_filtre_rotation_angles_hors_limite(angles_invalide: int) -> None:
    """Teste que les erreurs LimitesException sont levees avec des angles hors limites
    :arg angles_invalide
    """
    with pytest.raises(LimiteException, match="doit etre soit 90 ou 180 ou 270"):
        Rotation(angles_invalide)


def test_filtre_effet_miroir_renverse_verticalement_et_horizontalement(image: Image.Image) -> None:
    """Teste que effet miroir renverse l'image verticalemnt
    :arg image: l'image de test
    """
    largeur, hauteur = image.size

    resultat_horizontale = EffetMiroir(False).appliquer(image)
    resultat_vertical = EffetMiroir(True).appliquer(image)

    assert resultat_vertical.getpixel((0, 0)) == image.getpixel((0, hauteur - 1)), "L'image ne se renverse pas verticalement"
    assert resultat_horizontale.getpixel((0, 0)) == image.getpixel((largeur - 1, 0)), "L'image ne se renverse pas horizontalement"
