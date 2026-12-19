import sys

from PySide6.QtWidgets import QApplication
from qt_material import apply_stylesheet

from tp_2.core.gestionnaire_image import GestionnaireImage
from tp_2.ui.view import View


def main() -> None:
    """Permet de lancer l'Editeur d'image"""
    g = GestionnaireImage()

    app = QApplication(sys.argv)
    view = View(g)
    apply_stylesheet(app, theme='dark_red.xml')
    view.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
