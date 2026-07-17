from voice.stt import STT
from voice.tts import TTS
from voice.wakeword import WakeWord
import time


class Voice:

    def __init__(self):

        self.stt = STT()
        self.tts = TTS()
        self.wakeword = WakeWord()

        print("🎙 Voice System Ready.")

    # ===========================

    def listen(self):
        return self.stt.listen()

    # ===========================

    def speak(self, text):
        self.tts.speak(text)

    # ===========================

    def stop(self):
        self.tts.stop()

    # ===========================

    def detect_wakeword(self, text):
        return self.wakeword.detect(text)

    # ===========================

    def detect_sleep(self, text):
        return self.wakeword.detect_sleep(text)

    # ===========================
    # PAUSE / RESUME STT
    # ===========================

    def pause_listening(self):

        print("🛑 STT Paused")

        self.stt.pause()

    # ===========================

    def resume_listening(self):

        print("⏳ Waiting before listening...")

        time.sleep(1.0)

        print("🧹 Clearing microphone buffer...")

        self.stt.audio.clear()

        self.stt.resume()

        print("🎤 STT Resumed")

    # ===========================

    def shutdown(self):

        self.stt.shutdown()