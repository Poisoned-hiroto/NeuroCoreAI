import time

from core.brain import Brain
from voice.voice import Voice
from memory.memory_manager import MemoryManager
from memory.chat_history import ChatHistory


class Assistant:

    def __init__(self):

        self.voice = Voice()

        self.brain = Brain()

        self.memory = MemoryManager()

        self.history = ChatHistory()

        self.remember_patterns = [

            "remember",

            "my name is",

            "my birthday",

            "my goal",

            "i like",

            "i built you",

            "i created you",

            "my brother",

            "my sister",

            "my friend",

            "my girlfriend"

        ]

    # ==========================================
    # STARTUP
    # ==========================================

    def startup(self):

        greeting = "Hello Rehmat. I'm online and ready."

        print(f"🤖 Neuro: {greeting}")

        self.speak(greeting)

        time.sleep(0.5)

    # ==========================================
    # MEMORY
    # ==========================================

    def save_memory_if_needed(self, command):

        command = command.strip()

        if any(
            p in command.lower()
            for p in self.remember_patterns
        ):
            self.memory.save(command)

    # ==========================================
    # PROMPT
    # ==========================================

    def build_prompt(self, command):

        memories = self.memory.retrieve(command)

        history = self.history.load()[-5:]

        history_text = ""

        for item in history:

            history_text += (
                f"User: {item['user']}\n"
                f"Assistant: {item['bot']}\n\n"
            )

        return f"""

Relevant memories:

{chr(10).join(memories)}

Recent conversation:

{history_text}

Current user message:

{command}

Rules:

- Answer ONLY the current message.
- Ignore unrelated history.
- Ignore unrelated memories.
- Use memories only if directly relevant.
- Never invent previous conversations.
- Never assume things the user never said.
- Be natural.
- Be concise.

"""

    # ==========================================
    # THINK
    # ==========================================

    def think(self, command):

        self.save_memory_if_needed(command)

        prompt = self.build_prompt(command)

        reply = self.brain.ask(prompt)

        self.history.save(
            command,
            reply
        )

        return reply

    # ==========================================
    # SPEAK
    # ==========================================

    def speak(self, text):

        print("🛑 Pausing STT...")

        self.voice.pause_listening()

        self.voice.speak(text)

        print("⏳ Waiting for TTS...")

        self.voice.tts.wait_until_done()

        print("🧹 Clearing audio buffer...")

        self.voice.stt.audio.clear()

        print("🎤 Resuming STT...")

        self.voice.resume_listening()

    # ==========================================
    # LISTEN
    # ==========================================

    def listen(self):

        return self.voice.listen()

    # ==========================================
    # REPLY
    # ==========================================

    def reply(self, command):

        reply = self.think(command)

        self.speak(reply)

        return reply

    # ==========================================
    # WAKE WORD
    # ==========================================

    def wake_detected(self, text):

        return self.voice.detect_wakeword(text)

    # ==========================================
    # SLEEP WORD
    # ==========================================

    def sleep_detected(self, text):

        return self.voice.detect_sleep(text)

    # ==========================================
    # SHUTDOWN
    # ==========================================

    def shutdown(self):

        self.voice.shutdown()