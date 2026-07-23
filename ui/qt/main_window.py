import sys
import os

project_root = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".."
    )
)

if project_root not in sys.path:
    sys.path.insert(0, project_root)

from PySide6.QtCore import (
    Qt,
    Slot
)

from PySide6.QtGui import (
    QColor,
    QFont,
)

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSizePolicy,
)

from ui.qt.chat_widget import ChatWidget
from ui.qt.video_orb import VideoOrbWidget
from ui.qt.worker import AssistantWorker
from ui.qt.controller import UIController


class MainWindow(QWidget):

    # ==========================================
    # INIT
    # ==========================================

    def __init__(self):

        super().__init__()

        self.setWindowTitle("NeuroCoreAI")

        self.resize(1500, 900)

        self.setMinimumSize(1280, 820)

        # ======================================
        # THEME COLORS
        # ======================================

        self.theme = {

            "idle": "#D9C84F",

            "listening": "#2EFF9B",

            "thinking": "#4C74FF",

            "speaking": "#FF4A4A",

            "offline": "#707070",

            "sleeping": "#6EA8FF",

        }

        self.current_color = self.theme["idle"]

        # ======================================
        # WINDOW STYLE
        # ======================================

        self.setObjectName("window")

        self.setStyleSheet(f"""

        QWidget#window{{
            background:#0B0B0D;
            color:white;
            font-family:'Segoe UI';
        }}

        QLabel{{
            background:transparent;
            color:white;
        }}
        """)
        # ======================================
        # MAIN LAYOUT
        # ======================================

        self.layout = QVBoxLayout(self)

        self.layout.setContentsMargins(
            22,
            18,
            22,
            22
        )

        self.layout.setSpacing(22)

        # ======================================
        # HEADER
        # ======================================

        self.header = QFrame()

        self.header.setObjectName("header")

        self.header.setStyleSheet(f"""

        QFrame#header{{

            background:qlineargradient(
                x1:0,y1:0,
                x2:1,y2:0,
                stop:0 #1A1A1F,
                stop:0.5 #2A2C35,
                stop:1 #1A1A1F
            );

            border-radius:28px;

            border:1px solid rgba(255,255,255,18);

        }}

        """)

        self.header_layout = QHBoxLayout(self.header)

        self.header_layout.setContentsMargins(
            28,
            18,
            28,
            18
        )

        self.header_layout.setSpacing(25)

        self.layout.addWidget(self.header)

        # ======================================
        # LOGO
        # ======================================

        self.logo = QLabel("🧠 NeuroCoreAI")

        self.logo.setFont(
            QFont(
                "Segoe UI",
                28,
                QFont.Bold
            )
        )

        self.header_layout.addWidget(
            self.logo,
            alignment=Qt.AlignLeft | Qt.AlignTop
        )

        self.header_layout.addStretch()

        # ======================================
        # CENTER
        # ======================================

        self.center = QVBoxLayout()

        self.center.setSpacing(18)

        self.center.setAlignment(Qt.AlignCenter)

        self.header_layout.addLayout(
            self.center,
            stretch=1
        )

        self.title = QLabel("🧠 NeuroCoreAI")

        self.title.setAlignment(Qt.AlignCenter)

        self.title.setFont(
            QFont(
                "Segoe UI",
                30,
                QFont.Bold
            )
        )

        self.center.addWidget(self.title)

        # ======================================
        # MODE SWITCH
        # ======================================

        self.mode_frame = QFrame()

        self.mode_frame.setObjectName("modeFrame")

        self.mode_frame.setStyleSheet("""

        QFrame#modeFrame{

            background:#202026;

            border-radius:32px;

            border:1px solid rgba(255,255,255,20);

        }

        """)

        mode_layout = QHBoxLayout(self.mode_frame)

        mode_layout.setContentsMargins(
            8,
            8,
            8,
            8
        )

        mode_layout.setSpacing(10)

        self.audio_btn = QPushButton("🎙  Audio")

        self.text_btn = QPushButton("💬  Text")

        for button in (
            self.audio_btn,
            self.text_btn
        ):

            button.setCheckable(True)

            button.setCursor(Qt.PointingHandCursor)

            button.setMinimumWidth(180)

            button.setMinimumHeight(56)

        self.audio_btn.setChecked(True)

        mode_layout.addWidget(self.audio_btn)

        mode_layout.addWidget(self.text_btn)

        self.center.addWidget(
            self.mode_frame,
            alignment=Qt.AlignCenter
        )

        # ======================================
        # RIGHT PANEL
        # ======================================

        self.right_panel = QVBoxLayout()

        self.right_panel.setAlignment(
            Qt.AlignTop |
            Qt.AlignHCenter
        )

        self.right_panel.setSpacing(12)

        self.header_layout.addLayout(
            self.right_panel
        )

        # ======================================
        # ORB PANEL
        # ======================================

        self.orb_panel = QFrame()

        self.orb_panel.setObjectName("orbPanel")

        self.orb_panel.setStyleSheet("""

        QFrame#orbPanel{

            background:#050505;

            border-radius:28px;

            border:1px solid rgba(255,255,255,25);

        }

        """)

        orb_layout = QVBoxLayout(self.orb_panel)

        orb_layout.setContentsMargins(
            12,
            12,
            12,
            12
        )

        orb_layout.setSpacing(10)

        self.orb = VideoOrbWidget()

        self.orb.setSizePolicy(
            QSizePolicy.Fixed,
            QSizePolicy.Fixed
        )

        orb_layout.addWidget(
            self.orb,
            alignment=Qt.AlignCenter
        )

        self.status = QLabel("Listening")

        self.status.setAlignment(Qt.AlignCenter)

        self.status.setFont(
            QFont(
                "Segoe UI",
                12
            )
        )

        orb_layout.addWidget(
            self.status
        )

        self.right_panel.addWidget(
            self.orb_panel
        )
            # ======================================
        # CHAT PANEL
        # ======================================

        self.chat_panel = QFrame()

        self.chat_panel.setObjectName("chatPanel")

        self.chat_panel.setStyleSheet("""

        QFrame#chatPanel{

            background:rgba(25,25,30,220);

            border-radius:30px;

            border:1px solid rgba(255,255,255,20);

        }

        """)

        chat_panel_layout = QVBoxLayout(self.chat_panel)

        chat_panel_layout.setContentsMargins(
            22,
            22,
            22,
            20
        )

        chat_panel_layout.setSpacing(18)

        self.layout.addWidget(
            self.chat_panel,
            stretch=1
        )

        # ======================================
        # CHAT HEADER
        # ======================================

        self.chat_title = QLabel("Conversation")

        self.chat_title.setFont(
            QFont(
                "Segoe UI",
                18,
                QFont.Bold
            )
        )

        self.chat_title.setStyleSheet("""

        QLabel{

            color:white;

            padding-left:8px;

        }

        """)

        chat_panel_layout.addWidget(
            self.chat_title
        )

        # ======================================
        # CHAT AREA
        # ======================================

        self.chat = ChatWidget()

        self.chat.setObjectName("chatWidget")

        self.chat.setStyleSheet("""

        QWidget{

            background:transparent;

            border:none;

        }

        """)

        chat_panel_layout.addWidget(
            self.chat,
            stretch=1
        )

        # ======================================
        # INPUT CONTAINER
        # ======================================

        self.input_frame = QFrame()

        self.input_frame.setObjectName("inputFrame")

        self.input_frame.setStyleSheet("""

        QFrame#inputFrame{

            background:#18181D;

            border-radius:24px;

            border:1px solid rgba(255,255,255,18);

        }

        """)

        input_layout = QHBoxLayout(
            self.input_frame
        )

        input_layout.setContentsMargins(
            14,
            10,
            10,
            10
        )

        input_layout.setSpacing(12)

        chat_panel_layout.addWidget(
            self.input_frame
        )

        # ======================================
        # INPUT BOX
        # ======================================

        self.input = QLineEdit()

        self.input.setPlaceholderText(
            "Ask Neuro anything..."
        )

        self.input.setEnabled(False)

        self.input.setMinimumHeight(56)

        self.input.setStyleSheet("""

        QLineEdit{

            background:transparent;

            border:none;

            color:white;

            font-size:16px;

            padding-left:10px;

        }

        """)

        input_layout.addWidget(
            self.input,
            stretch=1
        )

        # ======================================
        # SEND BUTTON
        # ======================================

        self.send_btn = QPushButton("➜")

        self.send_btn.setEnabled(False)

        self.send_btn.setFixedSize(
            58,
            58
        )

        self.send_btn.setCursor(
            Qt.PointingHandCursor
        )

        self.send_btn.setStyleSheet(f"""

        QPushButton{{

            background:{self.current_color};

            border:none;

            border-radius:29px;

            color:white;

            font-size:22px;

            font-weight:bold;

        }}

        QPushButton:hover{{

            background:{self.current_color};

        }}

        """)

        input_layout.addWidget(
            self.send_btn
        )

        # ======================================
        # WORKER
        # ======================================

        self.worker = AssistantWorker()

        # ======================================
        # CONTROLLER
        # ======================================

        self.controller = UIController(
            self,
            self.worker
        )
        # ======================================
        # SIGNAL CONNECTIONS
        # ======================================

        self.audio_btn.clicked.connect(
            self.controller.enable_audio
        )

        self.text_btn.clicked.connect(
            self.controller.enable_text
        )

        self.send_btn.clicked.connect(
            self.controller.send_text
        )

        self.input.returnPressed.connect(
            self.controller.send_text
        )

        self.worker.user_signal.connect(
            self.chat.add_user
        )

        self.worker.neuro_signal.connect(
            self.chat.add_neuro
        )

        self.worker.status_signal.connect(
            self.update_status
        )

        self.worker.orb_signal.connect(
            self.update_orb
        )

        # ======================================
        # STATE COLORS
        # ======================================

        self.state_colors = {

            "idle": "#FFD54A",          # Yellow

            "listening": "#32D74B",     # Green

            "thinking": "#1E71DE",      # Blue

            "speaking": "#FF2121"       # Red

        }

        self.current_color = self.state_colors["idle"]

        self.apply_theme(self.current_color)

    # ======================================
    # APPLY THEME
    # ======================================

    def apply_theme(self, color):

        self.current_color = color

        self.setStyleSheet(f"""

        QWidget{{

            background:#090909;

            color:white;

            font-family:'Segoe UI';

        }}

        QPushButton{{

            background:#222222;

            color:white;

            border:none;

            border-radius:18px;

            padding:14px;

            font-size:15px;

        }}

        QPushButton:hover{{

            background:#2B2B2B;

        }}

        QPushButton:checked{{

            background:{color};

        }}

        QLabel{{

            color:white;

            background:transparent;

        }}

        """)

        self.header.setStyleSheet(f"""

        QFrame#header{{

            background:qlineargradient(

                x1:0,y1:0,

                x2:1,y2:0,

                stop:0 #151515,

                stop:0.5 {color},

                stop:1 #151515

            );

            border-radius:28px;

            border:1px solid rgba(255,255,255,20);

        }}

        """)

        self.chat_panel.setStyleSheet(f"""

        QFrame#chatPanel{{

            background:#131313;

            border-radius:30px;

            border:2px solid {color};

        }}

        """)

        self.orb_panel.setStyleSheet(f"""

        QFrame#orbPanel{{

            background:#050505;

            border-radius:28px;

            border:2px solid {color};

        }}

        """)

        self.mode_frame.setStyleSheet(f"""

        QFrame#modeFrame{{

            background:#1A1A1A;

            border-radius:30px;

            border:1px solid {color};

        }}

        """)

        self.input_frame.setStyleSheet(f"""

        QFrame#inputFrame{{

            background:#171717;

            border-radius:24px;

            border:1px solid {color};

        }}

        """)

        self.send_btn.setStyleSheet(f"""

        QPushButton{{

            background:{color};

            border:none;

            border-radius:29px;

            color:white;

            font-size:22px;

            font-weight:bold;

        }}

        QPushButton:hover{{

            background:{color};

        }}

        """)
        # ======================================
    # UPDATE STATUS
    # ======================================

    @Slot(str)
    def update_status(self, state):

        self.status.setText(state)

    # ======================================
    # UPDATE ORB
    # ======================================

    @Slot(str)
    def update_orb(self, state):

        self.orb.set_state(state)

        color = self.state_colors.get(
            state,
            self.state_colors["idle"]
        )

        self.apply_theme(color)
    
        self.chat.update_accent(color)

    # ======================================
    # START ASSISTANT
    # ======================================

    def start_assistant(self):

        if self.worker.isRunning():

            return

        self.worker.start()

    # ======================================
    # CLOSE EVENT
    # ======================================

    def closeEvent(self, event):

        try:

            if self.worker.isRunning():

                self.worker.stop()

                self.worker.wait(3000)

        except Exception as e:

            print(f"Worker Shutdown Error: {e}")

        try:

            self.orb.stop()

        except Exception:
            pass

        event.accept()