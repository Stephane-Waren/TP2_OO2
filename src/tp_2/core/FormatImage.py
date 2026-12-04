from enum import Enum

class FormatImage(Enum):
    """Les differents formats d'images
    Attributes:
        JPEG: JPEG
        PNG: PNG
        WEBP: WEBP
    """
    JPEG = (".jpeg",".jpg")
    PNG =(".png",)
    WEBP = (".webp",)
