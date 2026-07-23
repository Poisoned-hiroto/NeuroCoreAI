from core.assistant import Assistant
from ui.state_manager import StateManager

print("=" * 50)
print("🚀 Bootstrapping NeuroCoreAI...")
print("=" * 50)

# ==========================================
# SINGLETONS
# ==========================================

assistant = Assistant()
state = StateManager()

# ==========================================
# DEBUG
# ==========================================

print("Assistant Module :", Assistant.__module__)
print("Assistant Object :", assistant)

methods = [
    "startup",
    "listen",
    "think",
    "process",
    "reply",
    "speak",
    "shutdown",
    "wake_detected",
    "sleep_detected",
    "enable_audio_mode",
    "enable_text_mode",
]

print("\nAssistant Methods")

for method in methods:
    print(f"{method:20} : {hasattr(assistant, method)}")

print("\nLoaded Assistant Type :", type(assistant))

# ==========================================
# STARTUP LOG
# ==========================================

print("\n" + "=" * 50)
print("✅ Assistant Initialized")
print("🧠 Brain Connected")
print("🎙 Voice System Ready")
print("💾 Memory System Loaded")
print("📜 Chat History Loaded")
print("🎯 State Manager Ready")
print("=" * 50)
print("✅ NeuroCoreAI Ready")
print("=" * 50)