from PySide6.QtGui import QAction, QKeySequence, QCloseEvent
from PySide6.QtWidgets import QMainWindow, QHBoxLayout, QWidget, \
    QFileDialog, QMessageBox

from tp_2.core.apercu import Apercu
from tp_2.core.Exception.image_exception import ImageException
from tp_2.core.Exception.limite_exception import LimiteException
from tp_2.core.Filtres.fabrique_filtres import FabriqueFiltres
from tp_2.core.Filtres.type_filtre import TypeFiltre
from tp_2.core.formats_image import FormatImage
from tp_2.core.gestionnaire_image import GestionnaireImage
from tp_2.ui.dessin_view import DessinView
from tp_2.ui.filtre_view import FiltreView
from tp_2.ui.image_view import ImageView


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
        self._filtre_view = FiltreView()
        self._filtre_view.dessiner_signal.connect(self._ouvrir_fenetre_dessin)
        zone_editeur.addWidget(self._filtre_view)

        self._image_view = ImageView()

        zone_editeur.addWidget(self._image_view, 1)
        self._filtre_view.filtre_signal.connect(self._gerer_filtre)

        central_widget.setLayout(zone_editeur)
        self.setCentralWidget(central_widget)
        self._met_a_jour_statusBar()

    def _creer_menu(self) -> None:
        """cree une barre de menu"""
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("Fichier")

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
        self._appliquer_action.triggered.connect(self._appliquer)
        self._appliquer_action.setEnabled(False)
        toolbar.addAction(self._appliquer_action)

        self._annuler_action = QAction("Annuler", self)
        self._annuler_action.triggered.connect(self._annuler)
        self._annuler_action.setEnabled(False)
        self._annuler_action.setShortcut(QKeySequence.StandardKey.Undo)
        toolbar.addAction(self._annuler_action)
        toolbar.addSeparator()

        self._restaurer_action = QAction("Restaurer", self)
        self._restaurer_action.triggered.connect(self._restaurer)
        self._restaurer_action.setEnabled(False)
        toolbar.addAction(self._restaurer_action)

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
        self._appliquer_action.setEnabled(True)
        self._restaurer_action.setEnabled(True)
        self._annuler_action.setEnabled(True)
        self._filtre_view.degriser()
        self._met_a_jour_statusBar()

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

    def _gerer_filtre(self, type_filtre: TypeFiltre, valeur: int) -> None:
        """Gerer l'affectation des filtres"""
        if self._apercu is None:
            return

        self._type_choisi = type_filtre
        try:
            filtre = FabriqueFiltres.creer_filtre(type_filtre, valeur)
            self._apercu.previsualiser(filtre)
        except LimiteException as le:
            QMessageBox.warning(self, "Reglage invalide", str(le))
        self._gerer_affichage_image()

    def _appliquer(self) -> None:
        """applique le filtre selectionner"""
        if self._apercu is None:
            return
        try:
            self._apercu.confirmer_apercu()
        except ImageException as e:
            QMessageBox.warning(self, "Erreur", str(e))
        self._gerer_affichage_image()

    def _annuler(self) -> None:
        """Annule le filtre en apercu"""
        if self._apercu is None:
            return
        try:
            self._apercu.annuler_derniere_modification()
        except ImageException as e:
            QMessageBox.warning(self, "Erreur", str(e))

        self._gerer_affichage_image()

    def _restaurer(self) -> None:
        """Restaure l'image en enlevant toute les filtres appliques a l'image"""
        if self._apercu is None:
            return
        try:
            self._apercu.restaurer()
        except ImageException as e:
            QMessageBox.warning(self, "Erreur", str(e))
        self._gerer_affichage_image()

    def _met_a_jour_statusBar(self) -> None:
        """Met a jour les informations de la barre de status"""
        var = self._gestionnaire_image.apercu
        if self._apercu is None or var is None:
            self.statusBar().showMessage("No file")
            return

        text_image = var.donnee_editeur.chemin_fichier.name
        self.statusBar().showMessage(text_image)

    def closeEvent(self, event: QCloseEvent) -> None:
        """Demande confirmation avant la fermeture si l'image importer a ete modifier"""
        apercu = self._apercu
        if apercu is not None and (apercu.liste_filtre_appliquer or apercu.filtre_apercu is not None):
            reply = QMessageBox.question(
                self,
                "Quitter",
                f"L'image possede un filtre en apercu ou a subi des modification.\n Voulez vous quitter?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()

    def _ouvrir_fenetre_dessin(self) -> None:
        """Ouvre la fenetre de dessin"""
        if self._apercu is None:
            return

        if self._apercu.filtre_apercu is not None:
            question = QMessageBox.question(self,
                                            "Confirmation",
                                            "Un filtre est en apercu, voulez vous l'appliquer ou ouvrir la fenetre de dessin sans?",
                                            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, )
            if question == QMessageBox.StandardButton.Yes:
                self._apercu.confirmer_apercu()
            else:
                self._apercu.abandonner_apercu()

        # Ouvre une fenetre centree sur la fentre principale
        self._fenetre_dessin = DessinView(self._apercu.image_en_apercu, self)
        self._fenetre_dessin.exec()

        image_modifier = self._fenetre_dessin.image_modifier
        if image_modifier is None:
            return

        try:
            self._apercu.previsualiser_dessin(image_modifier)
        except ImageException as e:
            QMessageBox.warning(self, "Erreur", str(e))
        self._gerer_affichage_image()
