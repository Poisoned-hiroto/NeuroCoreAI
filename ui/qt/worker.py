from PySide6.QtCore import QThread, Signal

from core.bootstrap import assistant


class AssistantWorker(QThread):

    # ==========================================
    # SIGNALS
    # ==========================================

    user_signal = Signal(str)

    neuro_signal = Signal(str)

    status_signal = Signal(str)

    orb_signal = Signal(str)

    theme_signal = Signal(str)

    # ==========================================
    # INIT
    # ==========================================

    def __init__(self):

        super().__init__()

        self.running = True

        self.audio_enabled = True

    # ==========================================
    # UI STATE
    # ==========================================

    def set_state(self, state):

        names = {

            "idle": "Idle",

            "listening": "Listening",

            "thinking": "Thinking",

            "speaking": "Speaking",

            "sleeping": "Sleeping",

            "offline": "Offline"

        }

        self.status_signal.emit(

            names.get(

                state,

                state.capitalize()

            )

        )

        self.orb_signal.emit(state)

        self.theme_signal.emit(state)

    # ==========================================
    # AUDIO MODE
    # ==========================================

    def enable_audio(self):

        self.audio_enabled = True

        assistant.enable_audio_mode()

    # ==========================================

    def disable_audio(self):

        self.audio_enabled = False

        assistant.enable_text_mode()

    # ==========================================
    # STOP
    # ==========================================

    def stop(self):

        self.running = False

        try:

            assistant.shutdown()

        except Exception as e:

            print(f"Shutdown Error: {e}")
            # ==========================================
    # TEXT MODE
    # ==========================================

    def ask_text(self, text):

        text = text.strip()

        if not text:

            return

        # --------------------------------------
        # User Message
        # --------------------------------------

        self.user_signal.emit(text)

        # --------------------------------------
        # Thinking
        # --------------------------------------

        self.set_state("thinking")

        reply = assistant.process(text)

        # --------------------------------------
        # Assistant Reply
        # --------------------------------------

        self.neuro_signal.emit(reply)

        # --------------------------------------
        # Speaking
        # --------------------------------------

        self.set_state("speaking")

        self.msleep(120)

        assistant.speak(reply)

        # --------------------------------------
        # Back to Idle
        # --------------------------------------

        self.set_state("idle")
        # ==========================================
    # MAIN LOOP
    # ==========================================

    def run(self):

        self.set_state("idle")

        while self.running:

            # --------------------------------------
            # TEXT MODE
            # --------------------------------------

            if not self.audio_enabled:

                self.msleep(100)

                continue

            # --------------------------------------
            # WAIT FOR WAKE WORD
            # --------------------------------------

            self.set_state("listening")

            heard = assistant.listen()

            if not heard:

                continue

            if not assistant.wake_detected(heard):

                continue

            # --------------------------------------
            # WAKE RESPONSE
            # --------------------------------------

            reply = "Yes?"

            self.neuro_signal.emit(reply)

            self.set_state("speaking")

            self.msleep(120)

            assistant.speak(reply)

            self.set_state("idle")

            # --------------------------------------
            # CONVERSATION LOOP
            # --------------------------------------

            while self.running and self.audio_enabled:

                self.set_state("listening")

                command = assistant.listen()

                if not command:

                    break

                # ----------------------------------
                # SLEEP COMMAND
                # ----------------------------------

                if assistant.sleep_detected(command):

                    assistant.sleep()

                    self.set_state("sleeping")

                    break

                # ----------------------------------
                # USER MESSAGE
                # ----------------------------------

                self.user_signal.emit(command)

                # ----------------------------------
                # THINKING
                # ----------------------------------

                self.set_state("thinking")

                reply = assistant.process(command)

                # ----------------------------------
                # ASSISTANT REPLY
                # ----------------------------------

                self.neuro_signal.emit(reply)

                # ----------------------------------
                # SPEAKING
                # ----------------------------------

                self.set_state("speaking")

                self.msleep(120)

                assistant.speak(reply)

                # ----------------------------------
                # IDLE
                # ----------------------------------

                self.set_state("idle")

        self.set_state("offline")
        # ==========================================
    # INFO
    # ==========================================

    def is_running(self):

        return self.running

    # ==========================================
    # CLEANUP
    # ==========================================

    def __del__(self):

        try:

            self.stop()

        except Exception:

            pass