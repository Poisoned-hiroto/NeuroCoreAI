import os

from PySide6.QtCore import Qt, QUrl
from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtMultimediaWidgets import QVideoWidget

from ui.qt.resources import animation


class VideoOrbWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedSize(320, 320)
        self.setStyleSheet("background: transparent;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.video = QVideoWidget()
        layout.addWidget(self.video)

        self.audio = QAudioOutput()
        self.audio.setVolume(0)

        self.player = QMediaPlayer()
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video)

        self.player.mediaStatusChanged.connect(self.on_media_status)
        self.player.errorOccurred.connect(self.on_media_error)

        self.animations = {
            "idle": "idle.mp4",
            "listening": "listening.mp4",
            "thinking": "thinking.mp4",
            "speaking": "speaking.mp4"
        }

        self.current_state = None

        self.set_state("idle")

    # ------------------------------------------

    def set_state(self, state):

        if state == self.current_state:
            return

        if state not in self.animations:
            return

        self.current_state = state

        self.play(self.animations[state])

    # ------------------------------------------

    def play(self, filename):

        path = animation(filename)

        print("Loading:", path)

        if not os.path.exists(path):
            print("Missing:", path)
            return

        self.player.stop()

        self.player.setSource(
            QUrl.fromLocalFile(path)
        )

        self.player.play()

    # ------------------------------------------

    def on_media_status(self, status):

        if status == QMediaPlayer.EndOfMedia:

            self.player.setPosition(0)

            self.player.play()

    # ------------------------------------------

    def on_media_error(self, error, message):

        print("Video Error")
        print(error)
        print(message)

    # ------------------------------------------

    def stop(self):

        self.player.stop()

    # ------------------------------------------

    def closeEvent(self, event):

        self.stop()

        super().closeEvent(event)