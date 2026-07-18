from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QScrollArea
)


class ChatWidget(QWidget):

    def __init__(self):

        super().__init__()

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QScrollArea.NoFrame)

        self.container = QWidget()

        self.chat_layout = QVBoxLayout(self.container)
        self.chat_layout.setAlignment(Qt.AlignTop)
        self.chat_layout.setSpacing(12)

        self.scroll.setWidget(self.container)

        self.layout.addWidget(self.scroll)

    # =====================================

    def add_user(self, text):

        bubble = QLabel(f"👤 You\n\n{text}")

        bubble.setWordWrap(True)

        bubble.setFont(QFont("Segoe UI", 11))

        bubble.setStyleSheet("""

        QLabel{

            background:#2B2B2B;

            border-radius:12px;

            padding:15px;

            color:white;

        }

        """)

        self.chat_layout.addWidget(bubble)

        self.scroll.verticalScrollBar().setValue(

            self.scroll.verticalScrollBar().maximum()

        )

    # =====================================

    def add_neuro(self, text):

        bubble = QLabel(f"🤖 Neuro\n\n{text}")

        bubble.setWordWrap(True)

        bubble.setFont(QFont("Segoe UI", 11))

        bubble.setStyleSheet("""

        QLabel{

            background:#1E3A5F;

            border-radius:12px;

            padding:15px;

            color:white;

        }

        """)

        self.chat_layout.addWidget(bubble)

        self.scroll.verticalScrollBar().setValue(

            self.scroll.verticalScrollBar().maximum()

        )

    # =====================================

    def clear(self):

        while self.chat_layout.count():

            item = self.chat_layout.takeAt(0)

            widget = item.widget()

            if widget:

                widget.deleteLater()