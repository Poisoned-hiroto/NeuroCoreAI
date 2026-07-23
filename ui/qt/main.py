import sys

from PySide6.QtWidgets import QApplication

from ui.qt.splash import SplashScreen
from ui.qt.main_window import MainWindow


class NeuroApp:

    # ==========================================
    # INIT
    # ==========================================

    def __init__(self):

        self.app = QApplication(sys.argv)

        self.window = None

        self.splash = SplashScreen()

        self.splash.finished.connect(
            self.launch
        )

    # ==========================================
    # LAUNCH MAIN WINDOW
    # ==========================================

    def launch(self):

        if self.window is not None:
            return

        self.window = MainWindow()

        self.window.show()

        self.window.start_assistant()

        if self.splash:

            self.splash.close()

            self.splash.deleteLater()

            self.splash = None

    # ==========================================
    # RUN APPLICATION
    # ==========================================

    def run(self):

        self.splash.show()

        sys.exit(
            self.app.exec()
        )


# ==========================================
# ENTRY POINT
# ==========================================

def main():

    NeuroApp().run()


if __name__ == "__main__":

    main()