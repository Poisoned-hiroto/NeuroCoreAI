import sys
import os

project_root = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(project_root)

import customtkinter as ctk
import tkinter as tk
import threading
import math
import random

from voice.voice import Voice
from core.brain import Brain
from memory.memory_manager import MemoryManager
from memory.chat_history import ChatHistory


# ========= SYSTEMS =========

voice = Voice()
brain = Brain()
memory = MemoryManager()
history = ChatHistory()


# ========= APP =========

ctk.set_appearance_mode("dark")

app = ctk.CTk()

app.geometry("1200x700")
app.title("🧠 NeuroCoreAI")


# ========= STATE =========

state = "idle"

def set_state(new_state):

    global state

    state = new_state

    app.after(
        0,
        lambda: status.configure(
            text=f"Status: {new_state.upper()}"
        )
    )


# ========= MAIN =========

frame = ctk.CTkFrame(app)
frame.pack(fill="both", expand=True)


title = ctk.CTkLabel(
    frame,
    text="NeuroCoreAI",
    font=("Arial",28,"bold")
)

title.pack(pady=20)


canvas = tk.Canvas(
    frame,
    width=700,
    height=450,
    bg="#1a1a1a",
    highlightthickness=0
)

canvas.pack()


status = ctk.CTkLabel(
    frame,
    text="Status: IDLE",
    font=("Arial",18)
)

status.pack(pady=20)


# ========= ORB =========

cx = 350
cy = 220

base_radius = 60
pulse = 0


aura1 = canvas.create_oval(
    0,0,0,0,
    outline=""
)

aura2 = canvas.create_oval(
    0,0,0,0,
    outline=""
)

aura3 = canvas.create_oval(
    0,0,0,0,
    outline=""
)

orb = canvas.create_oval(
    0,0,0,0,
    fill="blue",
    outline=""
)


def animate():

    global pulse

    pulse += 0.05


    settings = {

        "idle":(1,5),
        "listening":(3,15),
        "thinking":(6,25),
        "speaking":(4,20)

    }

    speed,boost = settings.get(
        state,
        (1,5)
    )


    r=int(
        127+127*
        math.sin(pulse)
    )

    g=int(
        127+127*
        math.sin(
            pulse+2
        )
    )

    b=int(
        127+127*
        math.sin(
            pulse+4
        )
    )


    color=f"#{r:02x}{g:02x}{b:02x}"


    size=base_radius+(
        math.sin(
            pulse*speed
        )*boost
    )


    waves=[

        size+30,
        size+60,
        size+90
    ]

    auras=[

        aura1,
        aura2,
        aura3
    ]


    for aura,wave in zip(
        auras,
        waves
    ):

        canvas.coords(

            aura,

            cx-wave,
            cy-wave,

            cx+wave,
            cy+wave
        )

        canvas.itemconfig(
            aura,
            outline=color
        )


    canvas.coords(

        orb,

        cx-size,
        cy-size,

        cx+size,
        cy+size
    )

    canvas.itemconfig(
        orb,
        fill=color
    )


    app.after(
        30,
        animate
    )


# ========= WAKE SYSTEM =========

def wake_loop():

    greetings=[

        "Greetings.",

        "Hello.",

        "I'm listening.",

        "Yes?"
    ]


    while True:

        text=voice.listen()

        if not text:
            continue


        text=text.lower()

        print(
            "\nDetected:",
            text
        )


        if "hey neuro" in text:

            set_state(
                "listening"
            )

            greeting=random.choice(
                greetings
            )

            print(
                "Neuro:",
                greeting
            )

            voice.speak(
                greeting
            )


            command=voice.listen()

            if not command:

                set_state(
                    "idle"
                )

                continue


            print(
                "Command:",
                command
            )


            set_state(
                "thinking"
            )


            # only retrieve relevant memories

            memories="\n".join(
                memory.retrieve(
                    command
                )
            )


            # only last 5 chats

            recent=history.load()[-5:]

            chat=""


            for item in recent:

                chat += (

                    f"User:{item['user']}\n"

                    f"Neuro:{item['bot']}\n"
                )


            prompt=f"""
You are NeuroCoreAI.

Relevant memories:
{memories}

Recent conversation:
{chat}

Rules:

- Use memories ONLY if relevant
- NEVER dump all memories
- NEVER list memory database
- If user asks name answer directly
- Speak naturally
- Keep responses short
- Act like a real assistant

Current user message:
{command}
"""


            try:

                reply=brain.ask(
                    prompt
                )

            except Exception as e:

                print(
                    "Brain Error:",
                    e
                )

                reply="Something went wrong."


            print(
                "Reply:",
                reply
            )


            history.save(
                command,
                reply
            )


            set_state(
                "speaking"
            )


            try:

                voice.speak(
                    str(reply)
                )

            except Exception as e:

                print(
                    "Voice Error:",
                    e
                )


            set_state(
                "idle"
            )


# ========= START =========

thread=threading.Thread(
    target=wake_loop,
    daemon=True
)

thread.start()

animate()

app.mainloop()