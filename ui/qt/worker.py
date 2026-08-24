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

        # Audio mode is default
        self.audio_enabled = True

        # True while Neuro is speaking
        self.speaking = False

        # --------------------------------------
        # Connect TTS callbacks
        # --------------------------------------

        assistant.voice.tts.on_start = self.tts_started
        assistant.voice.tts.on_finish = self.tts_finished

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
    # TTS CALLBACKS
    # ==========================================

    def tts_started(self):

        self.speaking = True

        self.set_state("speaking")

    # ------------------------------------------

    def tts_finished(self):

        self.speaking = False

        if self.audio_enabled:

            self.set_state("listening")

        else:

            self.set_state("idle")

    # ==========================================
    # AUDIO MODE
    # ==========================================

    def enable_audio(self):

        self.audio_enabled = True

        assistant.enable_audio_mode()

        self.set_state("idle")

    # ------------------------------------------

    def disable_audio(self):

        self.audio_enabled = False

        assistant.enable_text_mode()

        self.set_state("idle")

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
        # Reply
        # --------------------------------------

        self.neuro_signal.emit(reply)

        # --------------------------------------
        # IMPORTANT
        # Text mode NEVER speaks.
        # --------------------------------------

        self.set_state("idle")

    # ==========================================
    # STARTUP GREETING
    # ==========================================

    def startup_greeting(self):

        greeting = assistant.startup()

        if not greeting:

            return

        self.neuro_signal.emit(greeting)

        assistant.speak(greeting)
    # ==========================================
    # MAIN LOOP
    # ==========================================

    def run(self):

        # -----------------------------
        # Startup Greeting
        # -----------------------------

        self.startup_greeting()

        while self.running:

            # ----------------------------------
            # TEXT MODE
            # ----------------------------------

            if not self.audio_enabled:

                self.msleep(100)

                continue

            # ----------------------------------
            # WAIT FOR WAKE WORD
            # ----------------------------------

            self.set_state("listening")

            heard = assistant.listen()

            if not heard:

                self.set_state("idle")

                continue

            if not assistant.wake_detected(heard):

                continue

            # ----------------------------------
            # WAKE RESPONSE
            # ----------------------------------

            wake_reply = "Yes?"

            self.neuro_signal.emit(wake_reply)

            assistant.speak(wake_reply)

            # Wait until speech finishes
            while self.speaking and self.running:

                self.msleep(25)

            # ----------------------------------
            # CONVERSATION LOOP
            # ----------------------------------

            while self.running and self.audio_enabled:

                self.set_state("listening")

                command = assistant.listen()

                if not command:

                    self.set_state("idle")

                    continue

                # ------------------------------
                # Sleep Command
                # ------------------------------

                if assistant.sleep_detected(command):

                    assistant.sleep()

                    self.set_state("sleeping")

                    break

                # ------------------------------
                # User Message
                # ------------------------------

                self.user_signal.emit(command)

                # ------------------------------
                # Thinking
                # ------------------------------

                self.set_state("thinking")

                reply = assistant.process(command)

                # ------------------------------
                # Assistant Reply
                # ------------------------------

                self.neuro_signal.emit(reply)

                # ------------------------------
                # Speak
                # ------------------------------

                assistant.speak(reply)

                # Stay responsive while speaking
                while self.speaking and self.running:

                    self.msleep(25)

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