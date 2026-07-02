from core.brain import Brain
from memory.memory_manager import MemoryManager

brain = Brain()
memory = MemoryManager()

print("===== NeuroCoreAI v0.3 =====")

while True:

    user = input("\nYou: ")

    if user.lower() == "exit":
        break

    remembered_patterns = [
        "my name is",
        "i built you",
        "i created you",
        "i like",
        "my goal is",
        "my interview",
        "my birthday",
        "remember"
    ]

    if any(x in user.lower() for x in remembered_patterns):

        memory.save(user)

        print("\nNeuro: I think this is important. I'll remember it.")

    if user.lower() == "what do you remember":

        saved = memory.load()

        print("\nNeuro remembers:")

        for item in saved:
            print("-", item)

        continue

    context = "\n".join(memory.load())

    prompt = f"""
    These are things you remember about the user:

    {context}

    User: {user}
    """

    reply = brain.ask(prompt)

    print("\nNeuro:", reply)