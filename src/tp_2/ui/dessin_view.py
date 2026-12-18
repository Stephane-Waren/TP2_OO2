from PIL import Image
from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import QDialog, QWidget, QColorDialog, QVBoxLayout, QHBoxLayout, QLabel, QSlider, \
    QSpinBox, QPushButton, QMessageBox

from tp_2.ui.canvas_widget import CanvasWidget


class DessinView(QDialog):
    """Fentre de dessin"""

    def __init__(self, image: Image.Image, parent: QWidget | None = None):
        super().__init__(parent)
        self._image = image
        self._est_modifier = False
        self._image_modifier : Image.Image | None = None
        self.init_ui()

    def init_ui(self) -> None:
        """Initialise l'interface de dessin"""
        self.setWindowTitle("EDITEUR D'IMAGE")
        self.resize(900, 600)

        self._canvas = CanvasWidget(self._image)
        self._canvas.dessin_modifier.connect(self._modifie_image)
        self.curseur_position = QPoint(0, 0)

        # Widget central et layout principal
        layout = QVBoxLayout()

        # Barre de contrôle (épaisseur et couleur)
        control_layout = QHBoxLayout()
        control_layout.addWidget(QLabel("Épaisseur :"))

        self._epaisseur_slider = QSlider(Qt.Orientation.Horizontal)
        self._epaisseur_slider.setRange(1, 30)
        self._epaisseur_slider.setValue(3)

        self._epaisseur_spinbox = QSpinBox()
        self._epaisseur_spinbox.setRange(1, 30)
        self._epaisseur_spinbox.setValue(3)

        # Synchronisation slider / spinbox
        self._epaisseur_slider.valueChanged.connect(self._epaisseur_spinbox.setValue)
        self._epaisseur_spinbox.valueChanged.connect(self._epaisseur_slider.setValue)
        self._epaisseur_slider.valueChanged.connect(self._canvas.modifier_epaisseur_stylo)

        control_layout.addWidget(self._epaisseur_slider)
        control_layout.addWidget(self._epaisseur_spinbox)

        # Contrôles de sélection de couleur
        control_layout.addSpacing(15)
        self.couleur_bouton = QPushButton("Couleur...")
        self.couleur_bouton.clicked.connect(self._choisir_couleur)
        control_layout.addWidget(self.couleur_bouton)

        # Aperçu de la couleur sélectionnée
        self._apercu_couleur = QLabel()
        self._apercu_couleur.setFixedSize(24, 24)
        self._apercu_couleur.setStyleSheet(
            f"background-color: {self._canvas.couleur_stylo.name()}; border: 1px solid #333;"
        )
        control_layout.addWidget(self._apercu_couleur)

        self._pinceau = QPushButton("Pinceau")
        control_layout.addWidget(self._pinceau)
        self._pinceau.clicked.connect(lambda: self._changer_mode_dessin("dessiner"))

        self._gomme = QPushButton("Gomme")
        control_layout.addWidget(self._gomme)
        self._gomme.clicked.connect(lambda: self._changer_mode_dessin("effacer"))

        control_layout.addStretch()

        bouton_appliquer  = QPushButton("Appliquer")
        control_layout.addWidget(bouton_appliquer)
        bouton_appliquer.clicked.connect(self._appliquer)

        layout.addLayout(control_layout)
        layout.addWidget(self._canvas)

        self.setLayout(layout)
    def _changer_mode_dessin(self, mode: str) -> None:
        """Change le mode de dessin"""
        self._canvas.modifier_mode_stylo(mode)

    def _choisir_couleur(self) -> None:
        """Ouvre une boite de choix de couleur"""
        couleur = QColorDialog.getColor(self._canvas.couleur_stylo, self, "Choisir la couleur du pinceau")
        if couleur.isValid():
            self._canvas.modifier_couleur_stylo(couleur)
            self._apercu_couleur.setStyleSheet(
                f"background-color: {couleur.name()}; border: 1px solid #333;"
            )
            self._changer_mode_dessin("dessiner")

    def _modifie_image(self) -> None:
        """MArque l'image comme modifiee"""
        self._est_modifier = True

    def closeEvent(self,event: QCloseEvent) -> None:
        """Réinitialise le canevas après confirmation si modifié."""
        if self._est_modifier:
            reply = QMessageBox.question(
                self,
                "Confirmation",
                "Vous devez appliquer les modification.Si vous avez fini, voulez vous utiliser cette nouvel image?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()

    def _appliquer(self) -> None:
        """Garde l'image modifier"""
        self._image_modifier = self._canvas.image_modifier()
        self._est_modifier = False
        QMessageBox.information(
            self, "Dessin applique",
            "Les modifications ont ete appliquer. Fermez la fenetre pour la previsualiser en apercu.",
        )
    @property
    def image_modifier(self)->Image.Image | None:
        """retourne l'image transformer"""
        return self._image_modifier

