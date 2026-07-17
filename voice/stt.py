import tempfile
import os

import numpy as np
from scipy.io.wavfile import write

from faster_whisper import WhisperModel

from voice.audio import AudioStream
from voice.vad import VoiceActivityDetector


class STT:

    def __init__(self):

        print("🧠 Loading Faster Whisper...")

        self.model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8"
        )

        self.audio = AudioStream()
        self.vad = VoiceActivityDetector()

        self.audio.start()

        # NEW
        self.enabled = True

        print("✅ Faster Whisper Ready.")

    # =====================================

    def pause(self):
        self.enabled = False

    def resume(self):
        self.enabled = True

    # =====================================

    def listen(self):

        if not self.enabled:
            return ""

        try:
            self.audio.clear()
            audio = self.vad.listen_until_silence(
                self.audio
            )

            if len(audio) == 0:
                return ""

            with tempfile.NamedTemporaryFile(
                suffix=".wav",
                delete=False
            ) as temp:

                wav_path = temp.name

            audio16 = np.int16(audio * 32767)

            write(
                wav_path,
                16000,
                audio16
            )

            print("🧠 Transcribing...")

            segments, info = self.model.transcribe(
                wav_path,
                beam_size=1,
                language="en",
                vad_filter=False
            )

            text = ""

            for segment in segments:
                text += segment.text

            os.remove(wav_path)

            text = text.strip().lower()

            print(f"👤 {text}")

            return text

        except Exception as e:

            print(f"❌ STT Error: {e}")

            return ""

    # =====================================

    def shutdown(self):

        self.audio.stop()