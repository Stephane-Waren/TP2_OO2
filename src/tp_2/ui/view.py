from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QHBoxLayout, QLabel, QWidget, \
    QFileDialog, QMessageBox

from tp_2.core.Apercu import Apercu
from tp_2.core.Exception.ImageException import ImageException
from tp_2.core.FormatImage import FormatImage
from tp_2.core.GestionnaireImage import GestionnaireImage
from tp_2.ui.ImageView import ImageView


class View(QMainWindow):
    """La fenetre principale"""

    def __init__(self, gestionnaire_image: GestionnaireImage) -> None:
        """initialise l'application"""
        super().__init__()
        self._gestionnaire_image = gestionnaire_image
        self._apercu: Apercu | None = None
        self.init_ui()

    def init_ui(self) -> None:
        """ Creer l'interface de l'application"""
        self.setWindowTitle("EDITEUR D'IMAGE")
        self.resize(900, 600)
        self._creer_menu()
        self._creer_toolbar()
        self.statusBar()

        central_widget = QWidget()
        zone_editeur = QHBoxLayout()

        self._layout_filtres = QVBoxLayout()
        self._layout_filtres.addWidget(QLabel("Filtres"))
        self._layout_filtres.addStretch()

        zone_editeur.addLayout(self._layout_filtres)

        self._image_view = ImageView()

        zone_editeur.addWidget(self._image_view)

        central_widget.setLayout(zone_editeur)
        self.setCentralWidget(central_widget)

    def _creer_menu(self) -> None:
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("Fichier")
        filtre_menu = menu_bar.addMenu("Filtre")

        self._importer_action = QAction("Importer", self)
        self._importer_action.setShortcut(QKeySequence.StandardKey.Open)
        self._importer_action.triggered.connect(self._importer)
        file_menu.addAction(self._importer_action)

        self._enregistrer_action = QAction("Enregistrer", self)
        self._enregistrer_action.setShortcut(QKeySequence.StandardKey.Save)
        file_menu.addAction(self._enregistrer_action)

        self._enregistrer_sous_action = QAction("Enregistrer sous...", self)
        self._enregistrer_sous_action.setShortcut(QKeySequence.StandardKey.SaveAs)
        file_menu.addAction(self._enregistrer_sous_action)
        file_menu.addSeparator()

        self._quitter_action = QAction("Quitter", self)
        self._quitter_action.setShortcut(QKeySequence.StandardKey.Quit)
        self._quitter_action.triggered.connect(self.close)
        file_menu.addAction(self._quitter_action)

    #         Faire la partie d'affichage des filtres apres les fichier

    def _creer_toolbar(self) -> None:
        """Ajoute la barre d'outils avec les fonctionnalites annuler et appliquer"""

        toolbar = self.addToolBar("Toolbar")

        self._appliquer_action = QAction("Appliquer", self)
        toolbar.addAction(self._appliquer_action)

        self._annuler_action = QAction("Annuler", self)
        toolbar.addAction(self._annuler_action)
        self._annuler_action.setShortcut("Ctrl+Z")  # Raccourci pour annuler

        toolbar.addSeparator()

    def _importer(self) -> None:
        texte_dialog = []
        for format_image in FormatImage:
            motifs = []
            for extension in format_image.value:
                motifs.append(f"*{extension}")
            texte_dialog.append(f"Images {format_image.name} ({' '.join(motifs)})")

        texte_dialog.append("Tous les fichiers (*)")
        filtre = ";;".join(texte_dialog)

        # le deballage, le _ veut dire que je ne me sert pas de cette variable elle contient juste les filtres pour le dialog dans importer
        chemin, _ = QFileDialog.getOpenFileName(self,
                                                "Importez un fichier",
                                                "",
                                                filtre)
        if not chemin:
            return

        try:
            self._apercu = self._gestionnaire_image.charger(chemin)
        except ImageException as e:
            QMessageBox.warning(self, "Erreur", str(e))

        self._gerer_affichage_image()

    def _gerer_affichage_image(self) -> None:
        """Gere l'affichage de l'image en tout temps"""
        if self._apercu is None:
            return
        self._image_view.afficher_image(self._apercu.image_en_apercu)
