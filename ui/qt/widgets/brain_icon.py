from math import sin

from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *


class BrainWidget(QWidget):

    def __init__(self):

        super().__init__()

        self.setFixedSize(44,44)

        self.color = QColor("#00ff8a")

        self.phase = 0

        self.state = "idle"

        self.timer = QTimer(self)

        self.timer.timeout.connect(self.animate)

        self.timer.start(16)


    def set_color(self,color):

        self.color = QColor(color)

        self.update()


    def set_state(self,state):

        self.state = state


    def animate(self):

        speed = {
            "idle":0.04,
            "listening":0.08,
            "thinking":0.22,
            "speaking":0.15,
            "sleeping":0.02,
            "offline":0.01
        }

        self.phase += speed.get(self.state,0.05)

        self.update()


    def paintEvent(self,event):

        p = QPainter(self)

        p.setRenderHint(QPainter.Antialiasing)

        pulse = abs(sin(self.phase))

        if self.state == "thinking":
            glow = 170 + pulse * 85
        elif self.state == "speaking":
            glow = 160 + pulse * 70
        elif self.state == "listening":
            glow = 120 + pulse * 45
        elif self.state == "sleeping":
            glow = 60
        elif self.state == "offline":
            glow = 30
        else:
            glow = 90 + pulse * 30

        glow_color = QColor(self.color)

        glow_color.setAlpha(int(glow))

        for i in range(6):

            pen = QPen(glow_color)

            pen.setWidth(8-i)

            p.setPen(pen)

            self.draw_brain(p)

        line = QPen(self.color)

        line.setWidth(2)

        p.setPen(line)

        self.draw_brain(p)


    def draw_brain(self,p):

        path = QPainterPath()

        path.moveTo(22,8)

        path.cubicTo(10,5,8,15,12,21)

        path.cubicTo(5,24,7,35,16,35)

        path.cubicTo(18,40,22,38,22,33)

        path.moveTo(22,8)

        path.cubicTo(34,5,36,15,32,21)

        path.cubicTo(39,24,37,35,28,35)

        path.cubicTo(26,40,22,38,22,33)

        p.drawPath(path)

        p.drawLine(22,10,22,34)

        p.drawArc(13,13,8,8,0,180*16)

        p.drawArc(23,13,8,8,0,180*16)

        p.drawArc(15,21,6,6,0,180*16)

        p.drawArc(23,21,6,6,0,180*16)

        p.drawArc(18,28,8,5,0,180*16)