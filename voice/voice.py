import time

from voice.stt import STT
from voice.tts import TTS
from voice.wakeword import WakeWord


class Voice:

    # ==================================
    # INIT
    # ==================================

    def __init__(self):

        self.stt = STT()
        self.tts = TTS()
        self.wakeword = WakeWord()

        # ------------------------------
        # TTS CALLBACKS
        # ------------------------------

        self.tts.on_start = self.pause_listening
        self.tts.on_finish = self.resume_listening

        print("🎙 Voice System Ready.")

    # ==================================
    # LISTEN
    # ==================================

    def listen(self):

        return self.stt.listen()

    # ==================================
    # SPEAK
    # ==================================

    def speak(self, text):

        self.tts.speak(text)

    # ==================================
    # STOP
    # ==================================

    def stop(self):

        self.tts.stop()

    # ==================================
    # WAKE WORD
    # ==================================

    def detect_wakeword(self, text):

        return self.wakeword.detect(text)

    # ==================================
    # SLEEP WORD
    # ==================================

    def detect_sleep(self, text):

        return self.wakeword.detect_sleep(text)

    # ==================================
    # PAUSE STT
    # ==================================

    def pause_listening(self):

        print("🛑 STT Paused")

        try:
            self.stt.pause()
        except Exception as e:
            print("Pause Error:", e)

    # ==================================
    # RESUME STT
    # ==================================

    def resume_listening(self):

        print("⏳ Waiting before listening...")

        time.sleep(0.5)

        print("🧹 Clearing microphone buffer...")

        try:

            self.stt.audio.clear()

        except Exception:
            pass

        try:

            self.stt.resume()

        except Exception as e:

            print("Resume Error:", e)

        print("🎤 STT Resumed")

    # ==================================
    # SHUTDOWN
    # ==================================

    def shutdown(self):

        self.tts.stop()

        self.stt.shutdown()