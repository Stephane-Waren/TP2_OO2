class LimiteException(Exception):
    """Aide a concevoir les exceptions lorsque les limites des filtres sont depasser
    Attributes:
        valeur (int): valeur entree
        message (str): message retouner
    """

    def __init__(self, valeur: int | float, message : str)->None:
        self.valeur = valeur
        super().__init__(message)
