import queue
import sounddevice as sd
import numpy as np


class AudioStream:

    def __init__(
        self,
        samplerate=16000,
        channels=1,
        blocksize=512
    ):

        self.samplerate = samplerate
        self.channels = channels
        self.blocksize = blocksize

        self.queue = queue.Queue()

        self.running = False
        self.stream = None

    # =======================================

    def callback(self, indata, frames, time, status):

        if status:
            print(status)

        if self.running:
            self.queue.put(indata.copy())

    # =======================================

    def start(self):

        if self.running:
            return

        self.running = True

        self.stream = sd.InputStream(
            samplerate=self.samplerate,
            channels=self.channels,
            dtype="float32",
            blocksize=self.blocksize,
            callback=self.callback
        )

        self.stream.start()

        print("🎤 Audio Stream Started")

    # =======================================

    def stop(self):

        if not self.running:
            return

        self.running = False

        if self.stream:

            self.stream.stop()
            self.stream.close()
            self.stream = None

        self.clear()

        print("🛑 Audio Stream Stopped")

    # =======================================

    def read(self):

        return self.queue.get()

    # =======================================

    def clear(self):

        while True:

            try:

                self.queue.get_nowait()

            except queue.Empty:

                break

    # =======================================

    def record_until(self, stop_event):

        chunks = []

        while not stop_event.is_set():

            chunk = self.read()

            chunks.append(chunk)

        if len(chunks) == 0:

            return np.array([], dtype=np.float32)

        return np.concatenate(
            chunks,
            axis=0
        ).flatten()