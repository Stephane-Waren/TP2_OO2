from abc import ABC, abstractmethod

class Filtre(ABC):

    def __init__(self,_nom):
        self._nom = _nom


    @abstractmethod
    def appliquer(self):
        pass