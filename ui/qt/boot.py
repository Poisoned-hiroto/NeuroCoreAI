from PySide6.QtCore import QThread, Signal


class BootWorker(QThread):

    finished = Signal()
    failed = Signal(str)

    # ==========================================
    # BOOT
    # ==========================================

    def run(self):

        try:

            print("=" * 60)
            print("🚀 Booting NeuroCoreAI...")
            print("=" * 60)

            from core.bootstrap import assistant

            # ----------------------------------
            # Check AI Backend
            # ----------------------------------

            if not assistant.brain.is_alive():

                self.failed.emit(
                    "Couldn't connect to Ollama.\nIs Ollama running?"
                )

                return

            # ----------------------------------
            # Preload Memory
            # ----------------------------------

            assistant.memory.load()

            # ----------------------------------
            # Preload Chat History
            # ----------------------------------

            assistant.history.load()

            # ----------------------------------
            # Warm up Assistant
            # ----------------------------------

            assistant.audio_mode = True
            assistant.sleeping = False

            print("🧠 Brain Ready")
            print("💾 Memory Ready")
            print("📜 Chat History Ready")
            print("🎤 Voice System Ready")
            print("✅ Backend Ready")
            print("=" * 60)

            self.finished.emit()

        except Exception as e:

            print("=" * 60)
            print("❌ Boot Failed")
            print(e)
            print("=" * 60)

            self.failed.emit(str(e))