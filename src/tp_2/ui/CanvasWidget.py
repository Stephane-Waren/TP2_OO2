from PIL.ImageQt import ImageQt, fromqimage
from PIL import Image
from PySide6.QtCore import Signal, QPoint, Qt
from PySide6.QtGui import QPixmap, QColor, QPaintEvent, QPainter, QMouseEvent, QPen
from PySide6.QtWidgets import QWidget


class CanvasWidget(QWidget):
    """Widget de dessin sur image"""
    mouvement_souris = Signal(QPoint)
    dessin_modifier = Signal()

    def __init__(self, image: Image.Image, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._pixmap = QPixmap.fromImage(ImageQt(image.convert('RGBA'))).scaled(
            600, 400, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
        )
        self.setFixedSize(self._pixmap.size())
        self._couleur_stylo = QColor("black")
        self._epaisseur_stylo = 3
        self._mode_stylo = "dessiner"
        self._derniere_positon_stylo: QPoint | None = None
        self.setMouseTracking(True)

    @property
    def derniere_positon_stylo(self) -> QPoint | None:
        """retourne la derniere positon du stylo"""
        return self._derniere_positon_stylo

    @property
    def mode_stylo(self) -> str:
        """retourne l'mode du stylo"""
        return self._mode_stylo

    @mode_stylo.setter
    def mode_stylo(self, mode: str) -> None:
        self._mode_stylo = mode

    @property
    def epaisseur_stylo(self) -> int:
        """retourne l'epaisseur du stylo"""
        return self._epaisseur_stylo

    @epaisseur_stylo.setter
    def epaisseur_stylo(self, epaisseur: int) -> None:
        self._epaisseur_stylo = epaisseur

    @property
    def couleur_stylo(self)->QColor:
        """retourne la couleur"""
        return self._couleur_stylo

    @couleur_stylo.setter
    def couleur_stylo(self, couleur: QColor) -> None:
        self._couleur_stylo = couleur

    def image_modifier(self) -> Image.Image:
        """Retourne l'image modifiee
        :returns: l'image modifie
        """
        # Transforme l'image au format de pillow
        return fromqimage(self._pixmap.toImage())

    def modifier_epaisseur_stylo(self, epaisseur: int) -> None:
        """Modifie l'epaisseur du stylo
        Args:
            epaisseur (int): l'epaisseur
        """
        self._epaisseur_stylo = epaisseur

    def modifier_couleur_stylo(self, couleur: QColor) -> None:
        """Modifie la couleur du stylo
        Args:
            couleur (QColor): la couleur
        """
        self._couleur_stylo = couleur

    def modifier_mode_stylo(self, mode: str) -> None:
        """Modifie le mode du stylo
        Args:
            mode (str): le mode effacer ou dessiner
        """
        self._mode_stylo = mode

    # def effacer_tout(self) -> None:
    #     """Efface toute les modifications apportees a l'image"""
    #     self._pixmap = QPixmap.fromImage(ImageQt(image.convert('RGBA')))
    #     self.update()
    #     self.dessin_modifier.emit()

    def paintEvent(self, event: QPaintEvent) -> None:
        """Dessine le pixmap sur la surface du widget"""
        painter = QPainter(self)
        painter.drawPixmap(0, 0, self._pixmap)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        """Enregistre la position du curseur de la souris"""
        if event.button() == Qt.MouseButton.LeftButton:
            self._derniere_positon_stylo = event.position().toPoint()

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        """Met a jour la position du curseur et trace si le bouton est enfoncer"""
        point_actuel = event.position().toPoint()
        self.mouvement_souris.emit(point_actuel)

        if (event.buttons() & Qt.MouseButton.LeftButton) and self._derniere_positon_stylo is not None:
            painter = QPainter(self._pixmap)

            # Espace de choix de couleur
            zone_couleur = Qt.GlobalColor.white if self._mode_stylo == "effacer" else self._couleur_stylo
            stylo = QPen(
                zone_couleur,
                self._epaisseur_stylo,
                Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap,
                Qt.PenJoinStyle.RoundJoin)
            painter.setPen(stylo)

            painter.drawLine(self._derniere_positon_stylo, point_actuel)
            painter.end()
            self._derniere_positon_stylo = point_actuel
            self.update()
            self.dessin_modifier.emit()

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        """Reinitialise le point de trace lorsquon lache le clic """
        if event.button() == Qt.MouseButton.LeftButton:
            self._derniere_positon_stylo = None
