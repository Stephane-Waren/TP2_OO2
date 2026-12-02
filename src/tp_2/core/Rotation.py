from tp_2.core.Filtre import Filtre


class NoirEtBlanc(Filtre):
    def __init__(self, _angle_rotation):
        self._angle_rotation = _angle_rotation

    def appliquer(self):
        return self._angle_rotation
