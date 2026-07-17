import sys
import os
import threading

project_root = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

sys.path.append(project_root)

from PySide6.QtCore import Qt, QUrl, Signal, QTimer
from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtMultimediaWidgets import QVideoWidget


class SplashScreen(QWidget):

    finished = Signal()

    def __init__(self):

        super().__init__()

        self.backend_ready = False
        self.video_finished = False

        # Small floating window
        self.setWindowFlags(
            Qt.FramelessWindowHint
        )

        self.resize(960, 540)

        self.move(
            (self.screen().geometry().width() - self.width()) // 2,
            (self.screen().geometry().height() - self.height()) // 2
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.video = QVideoWidget()
        layout.addWidget(self.video)

        self.player = QMediaPlayer()

        self.audio = QAudioOutput()
        self.audio.setVolume(1.0)

        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video)

        video_path = os.path.join(
            project_root,
            "assets",
            "intro.mp4"
        )

        self.player.setSource(
            QUrl.fromLocalFile(video_path)
        )

        self.player.mediaStatusChanged.connect(
            self.media_changed
        )

        threading.Thread(
            target=self.load_backend,
            daemon=True
        ).start()

        self.player.play()

    # ===================================

    def load_backend(self):

        print("🧠 Loading Backend...")

        from core.bootstrap import assistant

        self.assistant = assistant

        self.backend_ready = True

        print("✅ Backend Ready")

    # ===================================

    def media_changed(self, status):

        if status == QMediaPlayer.EndOfMedia:

            print("🎬 Video Finished")

            self.video_finished = True

            self.check_finish()

    # ===================================

    def check_finish(self):

        if self.backend_ready and self.video_finished:

            print("🚀 Launching Neuro...")

            QTimer.singleShot(
                100,
                self.finish
            )

    # ===================================

    def finish(self):

        self.finished.emit()

        self.close()