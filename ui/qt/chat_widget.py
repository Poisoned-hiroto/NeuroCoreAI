from PySide6.QtCore import (
    Qt,
    QPropertyAnimation,
    QEasingCurve
)

from PySide6.QtGui import (
    QFont,
    QColor,
    QPalette
)

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QScrollArea,
    QSizePolicy,
    QGraphicsOpacityEffect
)


class ChatWidget(QWidget):

    # ======================================
    # INIT
    # ======================================

    def __init__(self):

        super().__init__()

        self.accent = "#F6C344"

        self.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        # ======================================
        # MAIN LAYOUT
        # ======================================

        self.main_layout = QVBoxLayout(self)

        self.main_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        self.main_layout.setSpacing(0)

        # ======================================
        # SCROLL AREA
        # ======================================

        self.scroll = QScrollArea()

        self.scroll.setWidgetResizable(True)

        self.scroll.setFrameShape(
            QFrame.NoFrame
        )

        self.scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )

        self.scroll.setStyleSheet("""

        QScrollArea{

            background:transparent;

            border:none;

        }

        QScrollBar:vertical{

            width:8px;

            background:transparent;

        }

        QScrollBar::handle:vertical{

            background:#444444;

            border-radius:4px;

        }

        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical{

            height:0px;

        }

        """)

        self.main_layout.addWidget(
            self.scroll
        )

        # ======================================
        # CHAT CONTAINER
        # ======================================

        self.container = QWidget()

        self.container.setStyleSheet("""

        QWidget{

            background:transparent;

        }

        """)

        self.scroll.setWidget(
            self.container
        )

        self.chat_layout = QVBoxLayout(
            self.container
        )

        self.chat_layout.setAlignment(
            Qt.AlignTop
        )

        self.chat_layout.setContentsMargins(
            25,
            25,
            25,
            25
        )

        self.chat_layout.setSpacing(18)
    
        self.show_welcome()
        # ======================================
        # ACCENT COLOR
        # ======================================

    def set_accent(self, color):

        self.accent = color

    # ======================================
    # USER MESSAGE
    # ======================================

    def add_user(self, text):

        self.show()

        self.add_message(

            sender="👤 You",

            text=text,

            background="#2A2A2A",

            align=Qt.AlignRight

        )

    # ======================================
    # NEURO MESSAGE
    # ======================================

    def add_neuro(self, text):

        self.show()

        self.add_message(

            sender="🤖 Neuro",

            text=text,

            background="#171717",

            align=Qt.AlignLeft

        )

    # ======================================
    # MESSAGE BUILDER
    # ======================================

    def add_message(

        self,

        sender,

        text,

        background,

        align

    ):

        row = QHBoxLayout()

        row.setContentsMargins(

            0,

            0,

            0,

            0

        )

        if align == Qt.AlignRight:

            row.addStretch()

        card = QFrame()

        card.setMaximumWidth(720)

        card.setObjectName("messageCard")

        card.setStyleSheet(f"""

        QFrame#messageCard{{

            background:{background};

            border:1px solid {self.accent};

            border-radius:22px;

        }}

        """)

        card_layout = QVBoxLayout(card)

        card_layout.setContentsMargins(

            18,

            14,

            18,

            16

        )

        card_layout.setSpacing(8)

        title = QLabel(sender)

        title.setFont(

            QFont(

                "Segoe UI",

                10,

                QFont.Bold

            )

        )

        title.setStyleSheet(f"""

        QLabel{{

            color:{self.accent};

            background:transparent;

        }}

        """)

        card_layout.addWidget(title)

        body = QLabel(text)

        body.setWordWrap(True)

        body.setTextInteractionFlags(

            Qt.TextSelectableByMouse

        )

        body.setFont(

            QFont(

                "Segoe UI",

                11

            )

        )

        body.setStyleSheet("""

        QLabel{

            color:white;

            background:transparent;

            line-height:145%;

        }

        """)

        card_layout.addWidget(body)

        row.addWidget(card)

        if align == Qt.AlignLeft:

            row.addStretch()

        self.chat_layout.addLayout(row)
        # ======================================
    # FADE-IN ANIMATION
    # ======================================

        effect = QGraphicsOpacityEffect(card)

        card.setGraphicsEffect(effect)

        animation = QPropertyAnimation(
            effect,
            b"opacity"
        )

        animation.setDuration(280)

        animation.setStartValue(0)

        animation.setEndValue(1)

        animation.setEasingCurve(
            QEasingCurve.OutCubic
        )

        animation.start()

        # Prevent garbage collection

        card.animation = animation

        # ======================================
        # AUTO SCROLL
        # ======================================

        self.scroll.verticalScrollBar().setValue(

            self.scroll.verticalScrollBar().maximum()

        )

    # ======================================
    # UPDATE ACCENT
    # ======================================

    def update_accent(self, color):

        self.accent = color

        for i in range(self.chat_layout.count()):

            item = self.chat_layout.itemAt(i)

            layout = item.layout()

            if layout is None:

                continue

            for j in range(layout.count()):

                widget = layout.itemAt(j).widget()

                if widget is None:

                    continue

                if widget.objectName() != "messageCard":

                    continue

                widget.setStyleSheet(f"""

                QFrame#messageCard{{

                    background:#1A1A1A;

                    border:1px solid {self.accent};

                    border-radius:22px;

                }}

                """)

                title = widget.findChildren(QLabel)[0]

                title.setStyleSheet(f"""

                QLabel{{

                    color:{self.accent};

                    background:transparent;

                    font-weight:bold;

                }}

                """)
                # ======================================
    # SHOW WELCOME
    # ======================================

    def show_welcome(self):

        self.add_neuro(

            "Hello Rehmat.\n\nHow can I help you today?"

        )

    # ======================================
    # CLEAR CHAT
    # ======================================

    def clear(self):

        while self.chat_layout.count():

            item = self.chat_layout.takeAt(0)

            # Message Layout
            if item.layout():

                while item.layout().count():

                    child = item.layout().takeAt(0)

                    widget = child.widget()

                    if widget:

                        widget.deleteLater()

                del item

            # Direct Widget
            elif item.widget():

                item.widget().deleteLater()

        self.scroll.verticalScrollBar().setValue(0)

    # ======================================
    # SCROLL TO BOTTOM
    # ======================================

    def scroll_bottom(self):

        bar = self.scroll.verticalScrollBar()

        bar.setValue(bar.maximum())

    # ======================================
    # MESSAGE COUNT
    # ======================================

    def count(self):

        return self.chat_layout.count()

    # ======================================
    # SIZE HINT
    # ======================================

    def minimumSizeHint(self):

        return self.sizeHint()