from collections.abc import Callable

from tp_2.core.filtres.contraste import Contraste
from tp_2.core.filtres.effet_miroir import EffetMiroir
from tp_2.core.filtres.filtre import Filtre
from tp_2.core.filtres.luminosite import Luminosite
from tp_2.core.filtres.noir_et_blanc import NoirEtBlanc
from tp_2.core.filtres.rotation import Rotation
from tp_2.core.filtres.type_filtre import TypeFiltre


class FabriqueFiltres:
    """ Fabrique les filtres pour l'apercu de l'image"""

    _FILTRES: dict[TypeFiltre, Callable[[int], Filtre]] = {
        TypeFiltre.LUMINOSITE: lambda valeur: Luminosite(valeur),
        TypeFiltre.EFFET_MIROIR: lambda valeur: EffetMiroir(bool(valeur)),
        TypeFiltre.ROTATION: lambda valeur: Rotation(valeur),
        TypeFiltre.CONTRASTE: lambda valeur: Contraste(valeur),
        TypeFiltre.NOIR_ET_BLANC: lambda valeur: NoirEtBlanc()
    }

    @staticmethod
    def creer_filtre(type_filtre: TypeFiltre, valeur: int | bool = 0) -> Filtre:
        """Prend le type de filtre  et une valeur ou non et retourne le filtre associer
        Args:
            type_filtre (TypeFiltre): type de filtre
            valeur (int): valeur que prendra le filtre si besoin
        Returns:
            Le filtre deja pret a utiliser
            """

        return FabriqueFiltres._FILTRES[type_filtre](valeur)
