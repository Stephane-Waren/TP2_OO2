from tp_2.core.Filtres.Filtre import Filtre


class Contraste(Filtre):
    def __init__(self, _intensite):
        self._intensite = _intensite

    def appliquer(self):
        return self._intensite