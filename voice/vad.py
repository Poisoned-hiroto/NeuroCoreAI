import time
import numpy as np


class VoiceActivityDetector:

    def __init__(
        self,
        threshold=0.015,
        silence_duration=0.8
    ):

        self.threshold = threshold
        self.silence_duration = silence_duration

        # Ignore audio until this time
        self.ignore_until = 0

    # ======================================

    def cooldown(self, seconds=2.0):

        self.ignore_until = time.time() + seconds

    # ======================================

    def is_speech(self, chunk):

        if chunk is None or len(chunk) == 0:
            return False

        rms = np.sqrt(
            np.mean(
                np.square(chunk)
            )
        )

        return rms > self.threshold

    # ======================================

    def listen_until_silence(self, audio_stream):

        print("🎤 Waiting for speech...")

        frames = []

        speaking = False

        silence_start = None

        while True:

            chunk = audio_stream.read()

            # Ignore everything during cooldown
            if time.time() < self.ignore_until:
                continue

            if self.is_speech(chunk):

                if not speaking:

                    print("🟢 Speech detected")

                    speaking = True

                silence_start = None

                frames.append(chunk)

            elif speaking:

                frames.append(chunk)

                if silence_start is None:

                    silence_start = time.time()

                elif time.time() - silence_start >= self.silence_duration:

                    print("🔴 End of speech")

                    break

        if len(frames) == 0:

            return np.array([], dtype=np.float32)

        return np.concatenate(
            frames,
            axis=0
        ).flatten()