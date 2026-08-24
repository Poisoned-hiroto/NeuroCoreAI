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

from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSizePolicy,
    QDialog,
    QRadioButton,
    QButtonGroup,
)

from ui.qt.chat_widget import ChatWidget
from ui.qt.video_orb import VideoOrbWidget
from ui.qt.worker import AssistantWorker
from ui.qt.controller import UIController


class ThemeDialog(QDialog):

    def __init__(self, current_theme="advanced", parent=None):

        super().__init__(parent)

        self._theme = current_theme

        self.setWindowTitle("Appearance")
        self.setModal(True)
        self.setFixedWidth(320)

        root = QVBoxLayout(self)
        root.setContentsMargins(18, 18, 18, 18)
        root.setSpacing(14)

        title = QLabel("Choose theme")
        title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        root.addWidget(title)

        self.dark_btn = QRadioButton("Dark")
        self.light_btn = QRadioButton("Light")
        self.advanced_btn = QRadioButton("Advanced")

        group = QButtonGroup(self)
        group.addButton(self.dark_btn)
        group.addButton(self.light_btn)
        group.addButton(self.advanced_btn)

        if current_theme == "dark":
            self.dark_btn.setChecked(True)
        elif current_theme == "light":
            self.light_btn.setChecked(True)
        else:
            self.advanced_btn.setChecked(True)

        root.addWidget(self.dark_btn)
        root.addWidget(self.light_btn)
        root.addWidget(self.advanced_btn)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)

        cancel = QPushButton("Cancel")
        apply_btn = QPushButton("Apply")

        cancel.clicked.connect(self.reject)
        apply_btn.clicked.connect(self.accept)

        btn_row.addWidget(cancel)
        btn_row.addWidget(apply_btn)
        root.addLayout(btn_row)

        self.setStyleSheet("""
        QDialog {
            background: #0b0b0d;
            color: white;
            font-family: 'Segoe UI';
        }
        QLabel {
            color: white;
        }
        QRadioButton {
            spacing: 10px;
            padding: 8px 4px;
        }
        QPushButton {
            min-height: 40px;
            border-radius: 12px;
            border: 1px solid rgba(255,255,255,25);
            background: #17171a;
            color: white;
        }
        QPushButton:hover {
            border-color: #00ff8a;
        }
        """)

    def selected_theme(self):
        if self.dark_btn.isChecked():
            return "dark"
        if self.light_btn.isChecked():
            return "light"
        return "advanced"


class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("NeuroVis ai")
        self.resize(1500, 900)
        self.setMinimumSize(1280, 820)
        self.setObjectName("window")

        self.theme_mode = "advanced"
        self.current_state = "idle"

        self.state_colors = {
            "idle": "#00ff8a",
            "listening": "#00ff8a",
            "thinking": "#2f9cff",
            "speaking": "#ff4a4a",
            "sleeping": "#6ea8ff",
            "offline": "#707070",
        }

        self.theme_presets = {
            "dark": {
                "window_bg": "#000000",
                "panel_bg": "#0b0b0d",
                "panel_bg_2": "#101013",
                "text": "#f5f5f5",
                "muted": "#a7a7a7",
                "border": "rgba(255,255,255,18)",
                "accent": "#00ff8a",
                "button_bg": "#111114",
            },
            "light": {
                "window_bg": "#000000",
                "panel_bg": "#f7f8fb",
                "panel_bg_2": "#ffffff",
                "text": "#101214",
                "muted": "#50555d",
                "border": "rgba(0,0,0,16)",
                "accent": "#00b37a",
                "button_bg": "#ffffff",
            },
            "advanced": {
                "window_bg": "#000000",
                "panel_bg": "#0b0b0d",
                "panel_bg_2": "#101013",
                "text": "#f5f5f5",
                "muted": "#a7a7a7",
                "border": "rgba(255,255,255,18)",
                "accent": "#00ff8a",
                "button_bg": "#111114",
            },
        }

        self.current_accent = self.theme_presets[self.theme_mode]["accent"]

        self.root = QVBoxLayout(self)
        self.root.setContentsMargins(16, 14, 16, 16)
        self.root.setSpacing(14)

        self.hero = QFrame()
        self.hero.setObjectName("hero")
        self.hero.setMinimumHeight(290)

        hero_layout = QHBoxLayout(self.hero)
        hero_layout.setContentsMargins(10, 6, 10, 6)
        hero_layout.setSpacing(18)

        self.left_panel = QWidget()
        self.left_panel.setFixedWidth(320)
        left_layout = QVBoxLayout(self.left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(14)

        brand_row = QHBoxLayout()
        brand_row.setContentsMargins(0, 0, 0, 0)
        brand_row.setSpacing(12)

        self.brand_icon = QLabel("🧠")
        self.brand_icon.setFont(QFont("Segoe UI", 30, QFont.Bold))

        self.brand_name = QLabel("NeuroVis ai")
        self.brand_name.setFont(QFont("Segoe UI", 24, QFont.Bold))

        brand_row.addWidget(self.brand_icon)
        brand_row.addWidget(self.brand_name)
        brand_row.addStretch()
        left_layout.addLayout(brand_row)

        self.settings_btn = QPushButton("⚙")
        self.settings_btn.setObjectName("settingsBtn")
        self.settings_btn.setCursor(Qt.PointingHandCursor)
        self.settings_btn.setFixedSize(52, 52)
        self.settings_btn.clicked.connect(self.open_settings)

        left_layout.addWidget(self.settings_btn, alignment=Qt.AlignLeft)

        self.mode_frame = QFrame()
        self.mode_frame.setObjectName("modeFrame")
        mode_layout = QHBoxLayout(self.mode_frame)
        mode_layout.setContentsMargins(10, 10, 10, 10)
        mode_layout.setSpacing(10)

        self.audio_btn = QPushButton("Audio")
        self.audio_btn.setObjectName("modeBtn")
        self.audio_btn.setCheckable(True)
        self.audio_btn.setCursor(Qt.PointingHandCursor)

        self.text_btn = QPushButton("Text")
        self.text_btn.setObjectName("modeBtn")
        self.text_btn.setCheckable(True)
        self.text_btn.setCursor(Qt.PointingHandCursor)

        self.audio_btn.setChecked(True)

        mode_layout.addWidget(self.audio_btn)
        mode_layout.addWidget(self.text_btn)

        left_layout.addWidget(self.mode_frame)
        left_layout.addStretch()

        self.center_panel = QWidget()
        center_layout = QVBoxLayout(self.center_panel)
        center_layout.setContentsMargins(0, 0, 0, 0)
        center_layout.setSpacing(0)

        self.orb = VideoOrbWidget()
        self.orb.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.orb.setFixedSize(300, 300)

        center_layout.addStretch()
        center_layout.addWidget(self.orb, alignment=Qt.AlignCenter)
        center_layout.addStretch()

        self.right_panel = QWidget()
        self.right_panel.setFixedWidth(280)
        right_layout = QVBoxLayout(self.right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(14)

        self.status_card = QFrame()
        self.status_card.setObjectName("statusCard")
        status_layout = QVBoxLayout(self.status_card)
        status_layout.setContentsMargins(18, 18, 18, 18)
        status_layout.setSpacing(10)

        status_head = QHBoxLayout()
        status_head.setContentsMargins(0, 0, 0, 0)
        status_head.setSpacing(8)

        self.status_dot = QLabel("●")
        self.status_dot.setFont(QFont("Segoe UI", 16, QFont.Bold))

        self.status = QLabel("Status: Listening")
        self.status.setFont(QFont("Segoe UI", 15))

        status_head.addWidget(self.status_dot)
        status_head.addWidget(self.status)
        status_head.addStretch()

        self.model_label = QLabel("Neural Engine")
        self.cpu_label = QLabel("CPU 12%")
        self.ram_label = QLabel("RAM 3.1GB")

        for lbl in (self.model_label, self.cpu_label, self.ram_label):
            lbl.setFont(QFont("Segoe UI", 13))
            lbl.setStyleSheet("background: transparent;")

        status_layout.addLayout(status_head)
        status_layout.addSpacing(10)
        status_layout.addWidget(self.model_label)
        status_layout.addWidget(self.cpu_label)
        status_layout.addWidget(self.ram_label)
        status_layout.addStretch()

        right_layout.addWidget(self.status_card)
        right_layout.addStretch()

        hero_layout.addWidget(self.left_panel)
        hero_layout.addWidget(self.center_panel, stretch=1)
        hero_layout.addWidget(self.right_panel)

        self.chat_panel = QFrame()
        self.chat_panel.setObjectName("chatPanel")
        chat_panel_layout = QVBoxLayout(self.chat_panel)
        chat_panel_layout.setContentsMargins(18, 18, 18, 16)
        chat_panel_layout.setSpacing(14)

        self.chat = ChatWidget()
        self.chat.setObjectName("chatWidget")
        self.chat.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        chat_panel_layout.addWidget(self.chat, stretch=1)

        self.input_frame = QFrame()
        self.input_frame.setObjectName("inputFrame")
        input_layout = QHBoxLayout(self.input_frame)
        input_layout.setContentsMargins(14, 10, 10, 10)
        input_layout.setSpacing(12)

        self.plus_btn = QPushButton("+")
        self.plus_btn.setObjectName("plusBtn")
        self.plus_btn.setCursor(Qt.PointingHandCursor)
        self.plus_btn.setFixedSize(52, 52)
        self.plus_btn.clicked.connect(self.input_focus)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Type your message...")
        self.input.setEnabled(False)
        self.input.setMinimumHeight(52)

        self.mic_btn = QPushButton("🎤")
        self.mic_btn.setObjectName("micBtn")
        self.mic_btn.setCursor(Qt.PointingHandCursor)
        self.mic_btn.setFixedSize(52, 52)
        self.mic_btn.clicked.connect(self.controller_audio_mode)

        self.send_btn = QPushButton("Send ➜")
        self.send_btn.setObjectName("sendBtn")
        self.send_btn.setEnabled(False)
        self.send_btn.setCursor(Qt.PointingHandCursor)
        self.send_btn.setFixedHeight(52)

        input_layout.addWidget(self.plus_btn)
        input_layout.addWidget(self.input, stretch=1)
        input_layout.addWidget(self.mic_btn)
        input_layout.addWidget(self.send_btn)

        chat_panel_layout.addWidget(self.input_frame)

        self.root.addWidget(self.hero)
        self.root.addWidget(self.chat_panel, stretch=1)

        self.worker = AssistantWorker()
        self.controller = UIController(self, self.worker)

        self.audio_btn.clicked.connect(self.controller.enable_audio)
        self.text_btn.clicked.connect(self.controller.enable_text)
        self.send_btn.clicked.connect(self.controller.send_text)
        self.input.returnPressed.connect(self.controller.send_text)

        self.worker.user_signal.connect(self.chat.add_user)
        self.worker.neuro_signal.connect(self.chat.add_neuro)
        self.worker.status_signal.connect(self.update_status)
        self.worker.orb_signal.connect(self.update_orb)
        self.worker.theme_signal.connect(self.sync_theme)

        self.apply_theme(self.current_state)
        self.input_focus()

    def input_focus(self):
        self.input.setFocus()

    def controller_audio_mode(self):
        self.controller.enable_audio()

    def open_settings(self):
        dialog = ThemeDialog(self.theme_mode, self)
        if dialog.exec():
            self.theme_mode = dialog.selected_theme()
            self.apply_theme(self.current_state)
            self.sync_theme(self.current_state)

    def theme_values(self, state):
        preset = self.theme_presets[self.theme_mode]
        if self.theme_mode == "advanced":
            accent = self.state_colors.get(state, preset["accent"])
        else:
            accent = preset["accent"]
        return {
            **preset,
            "accent": accent,
        }

    def apply_theme(self, state="idle"):
        values = self.theme_values(state)
        self.current_accent = values["accent"]

        self.setStyleSheet(f"""
        QWidget#window {{
            background: {values["window_bg"]};
            color: {values["text"]};
            font-family: 'Segoe UI';
        }}
        QWidget {{
            color: {values["text"]};
            background: transparent;
        }}
        QFrame#hero {{
            background: transparent;
            border: none;
        }}
        QFrame#chatPanel {{
            background: {values["panel_bg"]};
            border: 1px solid {values["border"]};
            border-radius: 28px;
        }}
        QFrame#inputFrame {{
            background: {values["panel_bg_2"]};
            border: 1px solid {values["border"]};
            border-radius: 22px;
        }}
        QFrame#modeFrame {{
            background: {values["panel_bg_2"]};
            border: 1px solid {values["border"]};
            border-radius: 22px;
        }}
        QFrame#statusCard {{
            background: {values["panel_bg"]};
            border: 1px solid {values["border"]};
            border-radius: 24px;
        }}
        QLabel {{
            color: {values["text"]};
        }}
        QLabel#statusDot {{
            color: {values["accent"]};
        }}
        QPushButton {{
            background: {values["button_bg"]};
            color: {values["text"]};
            border: 1px solid {values["border"]};
            border-radius: 16px;
            padding: 10px 14px;
            font-size: 14px;
        }}
        QPushButton:hover {{
            border-color: {values["accent"]};
        }}
        QPushButton:checked {{
            background: {values["accent"]};
            color: {values["window_bg"]};
            border-color: {values["accent"]};
        }}
        QPushButton#settingsBtn {{
            font-size: 20px;
            padding: 0px;
        }}
        QPushButton#plusBtn,
        QPushButton#micBtn {{
            padding: 0px;
            font-size: 18px;
        }}
        QPushButton#sendBtn {{
            font-size: 15px;
            font-weight: 600;
            padding: 0px 20px;
        }}
        QPushButton#modeBtn {{
            min-height: 42px;
            padding: 8px 14px;
        }}
        QLineEdit {{
            background: transparent;
            border: none;
            color: {values["text"]};
            font-size: 16px;
            padding-left: 8px;
        }}
        """)

        self.status_dot.setStyleSheet(f"color: {values['accent']};")
        self.brand_icon.setStyleSheet(f"color: {values['accent']};")
        self.settings_btn.setStyleSheet(
            f"QPushButton#settingsBtn {{ background: {values['panel_bg_2']}; color: {values['accent']}; }}"
        )
        self.plus_btn.setStyleSheet(
            f"QPushButton#plusBtn {{ background: {values['panel_bg_2']}; color: {values['accent']}; }}"
        )
        self.mic_btn.setStyleSheet(
            f"QPushButton#micBtn {{ background: {values['panel_bg_2']}; color: {values['accent']}; }}"
        )
        self.send_btn.setStyleSheet(
            f"QPushButton#sendBtn {{ background: {values['accent']}; color: {values['window_bg']}; }}"
        )
        self.chat.update_accent(values["accent"])

    @Slot(str)
    def update_status(self, state):
        self.status.setText(f"Status: {state}")
        self.status_dot.setText("●")
        if self.theme_mode != "advanced":
            values = self.theme_values(state)
            self.status_dot.setStyleSheet(f"color: {values['accent']};")

    @Slot(str)
    def update_orb(self, state):
        self.current_state = state
        self.orb.set_state(state)
        if self.theme_mode == "advanced":
            self.apply_theme(state)

    @Slot(str)
    def sync_theme(self, state):
        if self.theme_mode == "advanced":
            self.apply_theme(state)

    def start_assistant(self):
        if not self.worker.isRunning():
            self.worker.start()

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