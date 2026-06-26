"""#! Punto de entrada de la aplicación."""
import sys

from PySide6.QtWidgets import QApplication

from frontend.main_window import ChatWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setStyle("Fusion")   #? base neutral; el QSS toma el control visual
    win = ChatWindow()
    win.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
