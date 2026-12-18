from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QGridLayout, QSlider, QHBoxLayout, QPushButton, QComboBox, \
    QMessageBox, QSizePolicy

from tp_2.core.exception.limite_exception import LimiteException
from tp_2.core.filtres.contraste import Contraste
from tp_2.core.filtres.fabrique_filtres import FabriqueFiltres
from tp_2.core.filtres.luminosite import Luminosite
from tp_2.core.filtres.rotation import Rotation
from tp_2.core.filtres.type_filtre import TypeFiltre


class FiltreView(QWidget):
    """ L'interface pour les filtres """

    filtre_signal = Signal(TypeFiltre, int)
    dessiner_signal = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._type_choisi: TypeFiltre | None = None
        self.init_ui()

    def init_ui(self) -> None:
        """Construit l'interface pour les filtres """

        self._tab_widget_filtre: list[QWidget] = []

        layout_filtre = QGridLayout()
        layout_filtre.setContentsMargins(0, 0, 0, 0)
        layout_filtre.setSpacing(0)

        titre = QLabel("Filtre")
        titre.setFixedHeight(10)
        titre.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # titre.setSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Fixed)
        layout_filtre.addWidget(titre, 0, 0, 1, 2)

        # widget luminosite
        longueur_luminosite_layout = QHBoxLayout()
        self._slider_luminosite = QSlider(Qt.Orientation.Horizontal)
        self._slider_luminosite.setRange(Luminosite.MIN, Luminosite.MAX)
        self._slider_luminosite.setValue(0)
        self._bouton_luminosite_moins = QPushButton("-")
        self._bouton_luminosite_plus = QPushButton("+")
        self._valeur_luminosite = QLabel("0")
        self._bouton_luminosite = QPushButton("Apercu")
        longueur_luminosite_layout.addWidget(QLabel("Luminosite"))
        longueur_luminosite_layout.addWidget(self._bouton_luminosite_moins)
        longueur_luminosite_layout.addWidget(self._slider_luminosite)
        longueur_luminosite_layout.addWidget(self._bouton_luminosite_plus)
        longueur_luminosite_layout.addWidget(self._valeur_luminosite)
        layout_filtre.addLayout(longueur_luminosite_layout, 1, 0)
        layout_filtre.addWidget(self._bouton_luminosite, 1, 1)
        self._tab_widget_filtre.append(self._slider_luminosite)
        self._tab_widget_filtre.append(self._bouton_luminosite_moins)
        self._tab_widget_filtre.append(self._bouton_luminosite_plus)

        # widget noir et blanc
        self._bouton_noir_et_blanc = QPushButton("Noir et blanc")
        layout_filtre.addWidget(self._bouton_noir_et_blanc, 2, 0)
        self._tab_widget_filtre.append(self._bouton_noir_et_blanc)

        # widget contraste
        longueur_contraste_layout = QHBoxLayout()
        self._slider_contraste = QSlider(Qt.Orientation.Horizontal)
        self._slider_contraste.setRange(Contraste.MIN, Contraste.MAX)
        self._slider_contraste.setValue(0)
        self._bouton_contraste_moins = QPushButton("-")
        self._bouton_contraste_plus = QPushButton("+")
        self._valeur_contraste = QLabel("0")
        longueur_contraste_layout.addWidget(QLabel("Contraste"))
        self._bouton_contraste = QPushButton("Apercu")
        longueur_contraste_layout.addWidget(self._bouton_contraste_moins)
        longueur_contraste_layout.addWidget(self._slider_contraste)
        longueur_contraste_layout.addWidget(self._bouton_contraste_plus)
        longueur_contraste_layout.addWidget(self._valeur_contraste)
        layout_filtre.addLayout(longueur_contraste_layout, 3, 0)
        layout_filtre.addWidget(self._bouton_contraste, 3, 1)
        self._tab_widget_filtre.append(self._slider_contraste)
        self._tab_widget_filtre.append(self._bouton_contraste_moins)
        self._tab_widget_filtre.append(self._bouton_contraste_plus)

        # widget effet_miroir
        self._bouton_effet_miroir = QPushButton("Effect miroir")
        layout_filtre.addWidget(self._bouton_effet_miroir, 4, 0)
        self._tab_widget_filtre.append(self._bouton_effet_miroir)

        # widget Rotation
        self._liste_angle_rotation = QComboBox()
        for angle_rotation in Rotation.LISTE_ANGLE:
            self._liste_angle_rotation.addItem(f"{angle_rotation}°", angle_rotation)

        self._bouton_rotation = QPushButton("Apercu")
        layout_filtre.addWidget(self._liste_angle_rotation, 5, 0)
        layout_filtre.addWidget(self._bouton_rotation, 5, 1)
        self._tab_widget_filtre.append(self._liste_angle_rotation)

        self._slider_luminosite.valueChanged.connect(self._valeur_luminosite.setNum)
        self._bouton_luminosite_moins.clicked.connect(lambda: self._diminuer_slider(self._slider_luminosite))
        self._bouton_luminosite_plus.clicked.connect(lambda: self._augmenter_slider(self._slider_luminosite))

        self._slider_contraste.valueChanged.connect(self._valeur_contraste.setNum)
        self._bouton_contraste_moins.clicked.connect(lambda: self._diminuer_slider(self._slider_contraste))
        self._bouton_contraste_plus.clicked.connect(lambda: self._augmenter_slider(self._slider_contraste))

        self._bouton_luminosite.clicked.connect(
            lambda: self._envoyer_donnees(TypeFiltre.LUMINOSITE, self._slider_luminosite.value()))
        self._bouton_contraste.clicked.connect(
            lambda: self._envoyer_donnees(TypeFiltre.CONTRASTE, self._slider_contraste.value()))
        self._bouton_effet_miroir.clicked.connect(lambda: self._envoyer_donnees(TypeFiltre.EFFET_MIROIR, 0))
        self._bouton_noir_et_blanc.clicked.connect(lambda: self._envoyer_donnees(TypeFiltre.NOIR_ET_BLANC, 0))
        self._bouton_rotation.clicked.connect(
            lambda: self._envoyer_donnees(TypeFiltre.ROTATION, self._liste_angle_rotation.currentData()))

        self._bouton_dessiner = QPushButton("Dessiner")
        self._tab_widget_filtre.append(self._bouton_dessiner)
        layout_filtre.addWidget(self._bouton_dessiner, 6, 0)
        self._bouton_dessiner.clicked.connect(self.dessiner_signal.emit)


        for filtre_widget in self._tab_widget_filtre:
            filtre_widget.setEnabled(False)

        #pour eviter l'etirement aleatoire
        text = QLabel("")
        layout_filtre.addWidget(text,7,0)
        self.setLayout(layout_filtre)

    @staticmethod
    def _diminuer_slider(slider: QSlider) -> None:
        """Diminue la valeur du slider"""
        slider.setValue(slider.value() - 1)

    @staticmethod
    def _augmenter_slider(slider: QSlider) -> None:
        """Augmente la valeur du slider"""
        slider.setValue(slider.value() + 1)

    def _envoyer_donnees(self, type_filtre: TypeFiltre, valeur: int) -> None:
        """envoie le signal de donnees des differents filtres"""
        self.filtre_signal.emit(type_filtre, valeur)

    def degriser(self) -> None:
        """degrise les widgets dans la zone de filtres"""
        for filtre_widget in self._tab_widget_filtre:
            filtre_widget.setEnabled(True)
