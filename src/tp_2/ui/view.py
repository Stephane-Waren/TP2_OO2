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

        zone_editeur.addWidget(self._image_view, 1)

        central_widget.setLayout(zone_editeur)
        self.setCentralWidget(central_widget)

    def _creer_menu(self) -> None:
        """cree une barre de menu"""
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("Fichier")
        filtre_menu = menu_bar.addMenu("Filtre")

        self._importer_action = QAction("Importer", self)
        self._importer_action.setShortcut(QKeySequence.StandardKey.Open)
        self._importer_action.triggered.connect(self._importer)
        file_menu.addAction(self._importer_action)

        self._enregistrer_action = QAction("Enregistrer", self)
        self._enregistrer_action.setShortcut(QKeySequence.StandardKey.Save)
        self._enregistrer_action.triggered.connect(self._enregistrer)
        file_menu.addAction(self._enregistrer_action)

        self._enregistrer_sous_action = QAction("Enregistrer sous...", self)
        self._enregistrer_sous_action.setShortcut(QKeySequence.StandardKey.SaveAs)
        self._enregistrer_sous_action.triggered.connect(self._enregistrer_sous)
        file_menu.addAction(self._enregistrer_sous_action)

        file_menu.addSeparator()

        self._quitter_action = QAction("Quitter", self)
        self._quitter_action.setShortcut(QKeySequence.StandardKey.Quit)
        self._quitter_action.triggered.connect(self.close)
        file_menu.addAction(self._quitter_action)

        self._enregistrer_action.setEnabled(False)
        self._enregistrer_sous_action.setEnabled(False)

    #         Faire la partie d'affichage des filtres apres les fichier

    def _creer_toolbar(self) -> None:
        """Ajoute la barre d'outils avec les fonctionnalites annuler et appliquer"""

        toolbar = self.addToolBar("Toolbar")

        self._appliquer_action = QAction("Appliquer", self)
        toolbar.addAction(self._appliquer_action)

        self._annuler_action = QAction("Annuler", self)
        toolbar.addAction(self._annuler_action)
        toolbar.addSeparator()

    @staticmethod
    def creer_filtre_dialog() -> str:
        """Creer les filtres pour les dialogues"""
        texte_dialog = []
        for format_image in FormatImage:
            motifs = []
            for extension in format_image.value:
                motifs.append(f"*{extension}")
            texte_dialog.append(f"Images {format_image.name} ({' '.join(motifs)})")

        texte_dialog.append("Tous les fichiers (*)")
        filtre = ";;".join(texte_dialog)
        return filtre

    def _importer(self) -> None:
        """Importe une image en local"""

        # le deballage, le _ veut dire que je ne me sert pas de cette variable elle contient juste les filtres pour le dialog dans importer
        chemin, _ = QFileDialog.getOpenFileName(self,
                                                "Importez un fichier",
                                                "",
                                                self.creer_filtre_dialog())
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
        self._enregistrer_action.setEnabled(True)
        self._enregistrer_sous_action.setEnabled(True)

    def _enregistrer(self) -> None:
        """Enregistre l'image en local"""
        try:
            self._gestionnaire_image.enregistrer()
            self.statusBar().showMessage("Image enregistrer avec success", 2000)
        except ImageException as e:
            QMessageBox.warning(self, "Erreur", str(e))

    def _enregistrer_sous(self) -> None:
        """Enregistre l'image sous un nouveau chemin"""

        chemin_par_defaut = ""
        if self._apercu is not None:
            chemin_par_defaut = str(self._apercu.donnee_editeur.chemin_fichier)

        nouveau_chemin, _ = QFileDialog.getSaveFileName(self, "Enregistrer sous", chemin_par_defaut,
                                                        self.creer_filtre_dialog())

        if not nouveau_chemin:
            return
        try:
            self._gestionnaire_image.enregistrer_sous(nouveau_chemin)
            self.statusBar().showMessage("Image enregistrer avec success", 2000)
        except ImageException as e:
            QMessageBox.warning(self, "Erreur", str(e))
