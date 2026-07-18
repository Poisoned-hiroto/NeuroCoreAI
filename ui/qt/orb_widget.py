from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QBrush, QPainter
from PySide6.QtWidgets import QWidget


class OrbWidget(QWidget):

    def __init__(self):

        super().__init__()

        self.setMinimumSize(320, 320)

        self.radius = 70
        self.direction = 1

        self.color = QColor(0, 170, 255)

        self.state = "idle"

        self.timer = QTimer()

        self.timer.timeout.connect(self.animate)

        self.timer.start(30)

    # ==================================

    def set_state(self, state):

        self.state = state

        if state == "idle":
            self.color = QColor(0,170,255)

        elif state == "listening":
            self.color = QColor(0,255,140)

        elif state == "thinking":
            self.color = QColor(255,170,0)

        elif state == "speaking":
            self.color = QColor(255,60,60)

    # ==================================

    def animate(self):

        if self.state == "idle":

            self.radius += self.direction * 0.25

        elif self.state == "listening":

            self.radius += self.direction * 0.9

        elif self.state == "thinking":

            self.radius += self.direction * 0.5

        elif self.state == "speaking":

            self.radius += self.direction * 1.2

        if self.radius >= 82:

            self.direction = -1

        elif self.radius <= 68:

            self.direction = 1

        self.update()

    # ==================================

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)

        painter.setBrush(QBrush(self.color))

        painter.setPen(Qt.NoPen)

        center = self.rect().center()

        painter.drawEllipse(
            center,
            int(self.radius),
            int(self.radius)
        )