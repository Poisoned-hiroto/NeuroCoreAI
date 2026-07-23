import os

from PySide6.QtCore import (
    Qt,
    Signal,
    QUrl,
    QTimer
)

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QMessageBox
)

from PySide6.QtMultimedia import (
    QMediaPlayer,
    QAudioOutput
)

from PySide6.QtMultimediaWidgets import (
    QVideoWidget
)

from ui.qt.resources import animation
from ui.qt.boot import BootWorker


class SplashScreen(QWidget):

    finished = Signal()

    # ==========================================
    # INIT
    # ==========================================

    def __init__(self):

        super().__init__()

        self.backend_ready = False
        self.video_finished = False
        self.finished_emitted = False

        self.setWindowFlags(
            Qt.FramelessWindowHint
        )

        self.setStyleSheet("""
        QWidget{
            background:#000000;
        }
        """)

        self.resize(1280, 720)

        self.center_window()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.video = QVideoWidget()

        self.video.setStyleSheet("""
        background:#000000;
        border:none;
        """)

        layout.addWidget(self.video)

        self.audio = QAudioOutput()
        self.audio.setVolume(1.0)

        self.player = QMediaPlayer()
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video)

        self.player.mediaStatusChanged.connect(
            self.video_status_changed
        )

        self.player.errorOccurred.connect(
            self.video_error
        )

        self.boot_worker = BootWorker()

        self.boot_worker.finished.connect(
            self.backend_loaded
        )

        self.boot_worker.failed.connect(
            self.backend_failed
        )

        self.load_intro()

        self.boot_worker.start()

    # ==========================================
    # CENTER
    # ==========================================

    def center_window(self):

        screen = self.screen().availableGeometry()

        self.move(

            (screen.width() - self.width()) // 2,

            (screen.height() - self.height()) // 2

        )

    # ==========================================
    # LOAD INTRO
    # ==========================================

    def load_intro(self):

        intro = animation("intro.mp4")

        print(f"🎬 Intro : {intro}")

        if not os.path.exists(intro):

            QMessageBox.critical(

                self,

                "NeuroCoreAI",

                f"Intro video not found:\n\n{intro}"

            )

            return

        self.player.setSource(

            QUrl.fromLocalFile(intro)

        )

        self.player.play()

    # ==========================================
    # BACKEND READY
    # ==========================================

    def backend_loaded(self):

        print("✅ Backend Ready")

        self.backend_ready = True

        self.check_finish()

    # ==========================================
    # BACKEND FAILED
    # ==========================================

    def backend_failed(self, error):

        self.player.stop()

        QMessageBox.critical(

            self,

            "NeuroCoreAI",

            error

        )

        self.close()

    # ==========================================
    # VIDEO STATUS
    # ==========================================

    def video_status_changed(self, status):

        if status != QMediaPlayer.EndOfMedia:

            return

        print("🎬 Intro Finished")

        self.video_finished = True

        self.check_finish()

    # ==========================================
    # VIDEO ERROR
    # ==========================================

    def video_error(self, error, message):

        print("=" * 60)
        print("❌ Intro Video Error")
        print(error)
        print(message)
        print("=" * 60)

    # ==========================================
    # READY?
    # ==========================================

    def check_finish(self):

        if self.finished_emitted:

            return

        if not self.backend_ready:

            return

        if not self.video_finished:

            return

        self.finished_emitted = True

        print("🚀 Launching NeuroCoreAI...")

        QTimer.singleShot(

            150,

            self.finish

        )

    # ==========================================
    # FINISH
    # ==========================================

    def finish(self):

        self.player.stop()

        self.finished.emit()

        self.close()