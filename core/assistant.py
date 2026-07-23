import random
import time

from core.brain import Brain
from voice.voice import Voice
from memory.memory_manager import MemoryManager
from memory.chat_history import ChatHistory


class Assistant:

    # ==========================================
    # INIT
    # ==========================================

    def __init__(self):

        # -------------------------
        # Core Systems
        # -------------------------

        self.voice = Voice()

        self.brain = Brain()

        self.memory = MemoryManager()

        self.history = ChatHistory()

        # -------------------------
        # Assistant State
        # -------------------------

        self.audio_mode = True

        self.sleeping = False

        self.user_name = "Rehmat"

        # -------------------------
        # Startup Greetings
        # -------------------------

        self.greetings = [

            "Hello Rehmat.",

            "Welcome back.",

            "Good to see you again.",

            "Systems online.",

            "I'm online and ready.",

            "Everything is running smoothly.",

            "Ready whenever you are."

        ]

        # -------------------------
        # Memory Triggers
        # -------------------------

        self.remember_patterns = [

            "remember",

            "my name is",

            "my birthday",

            "my goal",

            "i like",

            "i love",

            "i hate",

            "my brother",

            "my sister",

            "my girlfriend",

            "my friend",

            "i built you",

            "i created you"

        ]

    # ==========================================
    # STARTUP
    # ==========================================

    def startup(self):

        if not self.brain.is_alive():

            print("❌ Ollama is not running.")

            return False

        greeting = random.choice(
            self.greetings
        )

        print(f"🤖 Neuro: {greeting}")

        self.speak(greeting)

        time.sleep(0.3)

        return True

    # ==========================================
    # STATE
    # ==========================================

    def is_sleeping(self):

        return self.sleeping

    def is_audio_mode(self):

        return self.audio_mode

    def get_name(self):

        return self.user_name

    def set_name(self, name):

        self.user_name = name

    # ==========================================
    # MEMORY
    # ==========================================

    def save_memory_if_needed(self, command):

        command = command.strip()

        if not command:

            return

        lowered = command.lower()

        if any(

            trigger in lowered

            for trigger in self.remember_patterns

        ):

            self.memory.save(command)
    # ==========================================
    # PROMPT BUILDER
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

        memory_text = "\n".join(memories)

        prompt = f"""

Relevant memories:

{memory_text}

Recent conversation:

{history_text}

Current user message:

{command}

Rules:

- Answer the current message naturally.
- Use memories only if relevant.
- Ignore unrelated memories.
- Ignore unrelated history.
- Never invent facts.
- Keep replies concise.
- Sound natural.

"""

        return prompt

    # ==========================================
    # THINK
    # ==========================================

    def think(self, command):

        command = command.strip()

        if not command:

            return "I didn't hear anything."

        self.save_memory_if_needed(command)

        prompt = self.build_prompt(command)

        reply = self.brain.ask(prompt)

        self.history.save(

            command,

            reply

        )

        return reply

    # ==========================================
    # LISTEN
    # ==========================================

    def listen(self):

        return self.voice.listen()

    # ==========================================
    # SPEAK
    # ==========================================

    def speak(self, text):

        if not text:

            return

        self.voice.pause_listening()

        self.voice.speak(text)

        try:

            self.voice.tts.wait_until_done()

        except Exception:

            pass

        try:

            self.voice.resume_listening()

        except Exception:

            pass

    # ==========================================
    # REPLY
    # ==========================================

    def reply(self, command):

        command = command.strip()

        if not command:

            return ""

        reply = self.think(command)

        self.speak(reply)

        return reply
    # ==========================================
    # WAKE WORD
    # ==========================================

    def wake_detected(self, text):

        if not text:

            return False

        return self.voice.detect_wakeword(text)

    # ==========================================
    # SLEEP WORD
    # ==========================================

    def sleep_detected(self, text):

        if not text:

            return False

        return self.voice.detect_sleep(text)

    # ==========================================
    # AUDIO MODE
    # ==========================================

    def enable_audio_mode(self):

        self.audio_mode = True

        self.voice.resume_listening()

    # ==========================================
    # TEXT MODE
    # ==========================================

    def enable_text_mode(self):

        self.audio_mode = False

        self.voice.pause_listening()

    # ==========================================
    # SLEEP MODE
    # ==========================================

    def sleep(self):

        self.sleeping = True

        self.voice.pause_listening()

    # ==========================================

    def wake(self):

        self.sleeping = False

        self.voice.resume_listening()

    # ==========================================
    # SYSTEM COMMANDS
    # ==========================================

    def handle_system_command(self, command):

        text = command.lower().strip()

        # -------------------------
        # Mode Switching
        # -------------------------

        if "switch to text mode" in text:

            self.enable_text_mode()

            return "Switched to text mode."

        if "switch to audio mode" in text:

            self.enable_audio_mode()

            return "Switched to audio mode."

        # -------------------------
        # Sleep
        # -------------------------

        if text in [

            "go to sleep",

            "sleep",

            "sleep now"

        ]:

            self.sleep()

            return "Going to sleep."

        if text in [

            "wake up",

            "wake"

        ]:

            self.wake()

            return "I'm awake."

        # -------------------------
        # Shutdown
        # -------------------------

        if text in [

            "shutdown",

            "shut down",

            "exit",

            "quit"

        ]:

            self.shutdown()

            return "Goodbye."

        return None
    # ==========================================
    # PROCESS
    # ==========================================

    def process(self, command):

        command = command.strip()

        if not command:

            return ""

        # -------------------------
        # System Commands
        # -------------------------

        system_reply = self.handle_system_command(
            command
        )

        if system_reply:

            return system_reply

        # -------------------------
        # AI Response
        # -------------------------

        return self.think(command)

    # ==========================================
    # SHUTDOWN
    # ==========================================

    def shutdown(self):

        print("🛑 Neuro shutting down...")

        try:

            self.voice.shutdown()

        except Exception as e:

            print(f"Voice Shutdown Error: {e}")

    # ==========================================
    # INFO
    # ==========================================

    def info(self):

        return {

            "user": self.user_name,

            "audio_mode": self.audio_mode,

            "sleeping": self.sleeping,

            "model": self.brain.get_model()

        }

    # ==========================================
    # STRING
    # ==========================================

    def __repr__(self):

        return (

            f"<Assistant "

            f"user='{self.user_name}' "

            f"audio={self.audio_mode} "

            f"sleeping={self.sleeping}>"

        )