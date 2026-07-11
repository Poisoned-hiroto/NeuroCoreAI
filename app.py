from core.brain import Brain
from memory.memory_manager import MemoryManager

brain = Brain()
memory = MemoryManager()

print("=" * 40)
print("        NeuroCoreAI v0.3")
print("=" * 40)

remember_patterns = [
    "my name is",
    "i built you",
    "i created you",
    "i like",
    "my goal is",
    "my interview",
    "my birthday",
    "remember"
]

while True:

    user = input("\nYou: ").strip()

    if not user:
        continue

    if user.lower() in ["exit", "quit"]:
        print("\nNeuro: Goodbye! 👋")
        break

    # Save important memories
    if any(pattern in user.lower() for pattern in remember_patterns):

        memory.save(user)

        print("\nNeuro: Got it. I'll remember that.")

    # Show memories
    if user.lower() == "what do you remember":

        saved = memory.load()

        if not saved:
            print("\nNeuro: I don't remember anything yet.")
        else:
            print("\nNeuro remembers:")

            for item in saved:
                print(f"• {item}")

        continue

    # Build context
    context = "\n".join(memory.load())

    prompt = f"""
You are NeuroCoreAI.

User Memories:
{context}

Rules:

- Speak naturally.
- Keep replies short.
- Use memories only if relevant.
- Never list all memories unless asked.
- Act like a helpful AI assistant.

User:
{user}
"""

    reply = brain.ask(prompt)

    print(f"\nNeuro: {reply}")