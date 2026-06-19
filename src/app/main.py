from pathlib import Path
import sys

from PyQt6.QtWidgets import QApplication

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
	sys.path.insert(0, str(PROJECT_ROOT))

from src.app.controllers.app_controller import AppController
from src.app.view.main_window import MainWindow


def run():
	app = QApplication(sys.argv)
	window = MainWindow()
	window.controller = AppController(window)
	window.show()
	sys.exit(app.exec())


if __name__ == "__main__":
	run()
