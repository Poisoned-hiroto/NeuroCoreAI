from core.brain import Brain

brain = Brain()

print("===== NeuroCoreAI v0.1 =====")

while True:

    user = input("\nYou: ")

    if user.lower() == "exit":
        print("Goodbye!")
        break

    reply = brain.ask(user)

    print("\nNeuro:", reply)