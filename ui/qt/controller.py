from ui.qt.mode import UIMode


class UIController:

    # ==========================================
    # INIT
    # ==========================================

    def __init__(self, window, worker):

        self.window = window
        self.worker = worker

        self.mode = UIMode.AUDIO

    # ==========================================
    # AUDIO MODE
    # ==========================================

    def enable_audio(self):

        if self.mode == UIMode.AUDIO:
            return

        self.mode = UIMode.AUDIO

        self.worker.enable_audio()

        self.window.input.clear()

        self.window.input.setEnabled(False)

        self.window.send_btn.setEnabled(False)

        self.window.audio_btn.setChecked(True)

        self.window.text_btn.setChecked(False)

        self.window.update_status("Listening")

    # ==========================================
    # TEXT MODE
    # ==========================================

    def enable_text(self):

        if self.mode == UIMode.TEXT:
            return

        self.mode = UIMode.TEXT

        self.worker.disable_audio()

        self.window.input.setEnabled(True)

        self.window.send_btn.setEnabled(True)

        self.window.input.setFocus()

        self.window.audio_btn.setChecked(False)

        self.window.text_btn.setChecked(True)

        self.window.update_status("Text Mode")

    # ==========================================
    # SEND TEXT
    # ==========================================

    def send_text(self):

        if self.mode != UIMode.TEXT:
            return

        text = self.window.input.text().strip()

        if not text:
            return

        self.window.input.clear()

        self.worker.ask_text(text)

    # ==========================================
    # SET MODE
    # ==========================================

    def set_mode(self, mode):

        if mode == UIMode.AUDIO:

            self.enable_audio()

        else:

            self.enable_text()

    # ==========================================
    # GETTERS
    # ==========================================

    def current_mode(self):

        return self.mode

    def is_audio(self):

        return self.mode == UIMode.AUDIO

    def is_text(self):

        return self.mode == UIMode.TEXT