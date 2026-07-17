import sys
import os

from PySide6.QtWidgets import QApplication

from splash import SplashScreen
from main_window import MainWindow


project_root = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)


app = QApplication(sys.argv)

splash = SplashScreen()

window = None


def launch():

    global window

    splash.close()

    window = MainWindow()

    window.show()


splash.finished.connect(launch)

splash.show()

sys.exit(app.exec())