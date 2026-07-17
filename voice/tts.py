import threading
import queue

from pykokoro import build_pipeline, PipelineConfig


class TTS:

    def __init__(self):

        print("🔊 Loading Kokoro...")

        self.pipeline = build_pipeline(
            config=PipelineConfig(
                voice="af_bella"
            )
        )

        self.queue = queue.Queue()

        # True when NOT speaking
        self.finished = threading.Event()
        self.finished.set()

        threading.Thread(
            target=self.worker,
            daemon=True
        ).start()

        print("✅ Kokoro Ready.")

    # ==================================

    def worker(self):

        while True:

            text = self.queue.get()

            self.finished.clear()

            try:

                if text:

                    print(f"🔊 Neuro: {text}")

                    result = self.pipeline.run(text)

                    result.play()

            except Exception as e:

                print("❌ Kokoro:", e)

            finally:

                self.finished.set()

                self.queue.task_done()

    # ==================================

    def speak(self, text):

        if not text:
            return

        self.queue.put(str(text))

    # ==================================

    def wait_until_done(self):

        self.finished.wait()

    # ==================================

    def stop(self):

        while not self.queue.empty():

            try:

                self.queue.get_nowait()
                self.queue.task_done()

            except:

                break