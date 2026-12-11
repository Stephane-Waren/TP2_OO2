from PIL import Image
from PySide6.QtGui import QPixmap, QPaintEvent, QPainter
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget
from PIL.ImageQt import ImageQt


class ImageView(QWidget):
    """Le widget de l'image"""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._pixmap: QPixmap | None = None
        self.setMinimumSize(500, 400)

    def afficher_image(self, image: Image.Image) -> None:
        """Affiche l'image"""
        self._pixmap = QPixmap.fromImage(ImageQt(image.convert('RGBA')))
        self.update()

    def paintEvent(self, event: QPaintEvent) -> None:
        """Dessine l'image"""
        zone_image = QPainter(self)

        if self._pixmap is None:
            zone_image.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "Aucune Image importer")
            return

        image_reduite = self._pixmap.scaled(
            self.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
        )
        zone_affichage = image_reduite.rect()
        # Je place l'image qui est dans un rectangle au centre du rectangle du widget
        zone_affichage.moveCenter(self.rect().center())
        zone_image.drawPixmap(zone_affichage, image_reduite)
