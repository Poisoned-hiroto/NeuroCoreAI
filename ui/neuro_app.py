import sys
import os
import customtkinter as ctk

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from core.brain import Brain
from memory.memory_manager import MemoryManager

brain = Brain()
memory = MemoryManager()

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("1000x700")
app.title("NeuroCoreAI")

chatbox = ctk.CTkTextbox(
    app,
    width=900,
    height=500
)

chatbox.pack(pady=20)

entry = ctk.CTkEntry(
    app,
    width=700,
    placeholder_text="Talk to Neuro..."
)

entry.pack(side="left", padx=10, pady=10)


def send():

    user = entry.get()

    if not user:
        return

    chatbox.insert(
        "end",
        f"\n🧑 You: {user}\n"
    )

    memories = "\n".join(memory.load())

    prompt = f"""
    Memories:
    {memories}

    User:
    {user}
    """

    reply = brain.ask(prompt)

    chatbox.insert(
        "end",
        f"\n🧠 Neuro: {reply}\n"
    )

    chatbox.see("end")

    entry.delete(0, "end")


button = ctk.CTkButton(
    app,
    text="Send",
    command=send
)

button.pack(side="right", padx=10)

app.mainloop()