from tp_2.core.Filtres import Filtre


class Luminosite(Filtre):
    def __init__(self, _intensite : int |float):
        self._intensite = _intensite

    def appliquer(self):
        return self._intensite