import threading
import queue

from pykokoro import build_pipeline, PipelineConfig


class TTS:

    # ==================================
    # INIT
    # ==================================

    def __init__(self):

        print("🔊 Loading Kokoro...")

        self.pipeline = build_pipeline(
            config=PipelineConfig(
                voice="af_bella"
            )
        )

        self.queue = queue.Queue()

        # ----------------------------------
        # SPEECH STATE
        # ----------------------------------

        self.finished = threading.Event()
        self.finished.set()

        self.is_speaking = False

        # ----------------------------------
        # CALLBACKS
        # ----------------------------------

        self.on_start = None
        self.on_finish = None

        # ----------------------------------
        # WORKER THREAD
        # ----------------------------------

        threading.Thread(
            target=self.worker,
            daemon=True
        ).start()

        print("✅ Kokoro Ready.")

    # ==================================
    # WORKER
    # ==================================

    def worker(self):

        while True:

            text = self.queue.get()

            self.finished.clear()

            try:

                if not text:

                    continue

                print(f"🔊 Neuro: {text}")

                self.is_speaking = True

                if callable(self.on_start):

                    try:
                        self.on_start()
                    except Exception as e:
                        print("TTS on_start:", e)

                result = self.pipeline.run(text)

                result.play()

            except Exception as e:

                print("❌ Kokoro:", e)

            finally:

                self.is_speaking = False

                if callable(self.on_finish):

                    try:
                        self.on_finish()
                    except Exception as e:
                        print("TTS on_finish:", e)

                self.finished.set()

                self.queue.task_done()

    # ==================================
    # SPEAK
    # ==================================

    def speak(self, text):

        if not text:

            return

        self.queue.put(str(text))

    # ==================================
    # WAIT
    # ==================================

    def wait_until_done(self):

        self.finished.wait()

    # ==================================
    # STATUS
    # ==================================

    def speaking(self):

        return self.is_speaking

    # ==================================
    # STOP
    # ==================================

    def stop(self):

        while not self.queue.empty():

            try:

                self.queue.get_nowait()

                self.queue.task_done()

            except Exception:

                break