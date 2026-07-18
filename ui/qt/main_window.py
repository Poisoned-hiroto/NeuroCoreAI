import sys
import os
import threading
from ui.qt.chat_panel import ChatPanel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit
)

project_root = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

sys.path.append(project_root)

from core.bootstrap import assistant


class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("NeuroCoreAI")
        self.resize(1200, 850)

        self.setStyleSheet("""

        QWidget{

            background:#121212;
            color:white;

        }

        QTextEdit{

            background:#1e1e1e;
            border:none;
            border-radius:10px;
            padding:12px;
            font-size:15px;

        }

        """)

        layout = QVBoxLayout(self)

        layout.setContentsMargins(30,30,30,30)

        layout.setSpacing(20)

        title = QLabel("🧠 NeuroCoreAI")

        title.setAlignment(Qt.AlignCenter)

        title.setFont(
            QFont(
                "Segoe UI",
                24,
                QFont.Bold
            )
        )

        layout.addWidget(title)

        self.status = QLabel("Status : Idle")

        self.status.setAlignment(Qt.AlignCenter)

        self.status.setFont(
            QFont(
                "Segoe UI",
                13
            )
        )

        layout.addWidget(self.status)

        self.orb = QLabel("🔵")

        self.orb.setAlignment(Qt.AlignCenter)

        self.orb.setFont(
            QFont(
                "Segoe UI Emoji",
                90
            )
        )

        layout.addWidget(self.orb)

        self.chat = QTextEdit()

        self.chat.setReadOnly(True)

        layout.addWidget(self.chat)

        threading.Thread(
            target=self.assistant_thread,
            daemon=True
        ).start()

    # =====================================

    def log(self,text):

        self.chat.append(text)

    # =====================================

    def assistant_thread(self):

        greeting="Hello Rehmat. I'm online and ready."

        self.log(f"🤖 {greeting}")

        assistant.speak(greeting)

        while True:

            self.status.setText("Status : Listening")

            text=assistant.listen()

            if not text:
                continue

            if not assistant.wake_detected(text):
                continue

            assistant.speak("Yes?")

            while True:

                command=assistant.listen()

                if not command:
                    break

                self.log(f"👤 {command}")

                self.status.setText("Status : Thinking")

                reply=assistant.think(command)

                self.log(f"🤖 {reply}")

                self.status.setText("Status : Speaking")

                assistant.speak(reply)