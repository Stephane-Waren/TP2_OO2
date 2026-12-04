from tp_2.core.Filtres.Filtre import Filtre


class NoirEtBlanc(Filtre):
    def __init__(self, _est_en_vertical):
        self._est_en_vertical = _est_en_vertical

    def appliquer(self):
        return self._est_en_vertical