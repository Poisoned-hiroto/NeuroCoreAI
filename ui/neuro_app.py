import sys
import os

project_root = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)
sys.path.append(project_root)
import threading
import tkinter as tk
import customtkinter as ctk
from ui.orb import Orb
from ui.chat_panel import ChatPanel
# =========================
# SYSTEMS
# =========================
from core.bootstrap import assistant, state
# =========================
# APP
# =========================

ctk.set_appearance_mode("dark")

app = ctk.CTk()

app.title("🧠 NeuroCoreAI")
app.geometry("1200x850")


# =========================
# MAIN FRAME
# =========================

frame = ctk.CTkFrame(app)
frame.pack(fill="both", expand=True)


title = ctk.CTkLabel(
    frame,
    text="NeuroCoreAI",
    font=("Arial", 30, "bold")
)

title.pack(pady=(15, 10))


# =========================
# CHAT PANEL
# =========================

chat = ChatPanel(frame)


# =========================
# ORB
# =========================

canvas = tk.Canvas(
    frame,
    width=700,
    height=350,
    bg="#1a1a1a",
    highlightthickness=0
)

canvas.pack(pady=15)

orb = Orb(canvas)


# =========================
# STATUS
# =========================

status = ctk.CTkLabel(
    frame,
    text="Status : IDLE",
    font=("Arial", 18)
)

status.pack(pady=15)


# =========================
# STATE
# =========================

def set_state(new_state):

    state.set(new_state)

    orb.set_state(new_state)

    app.after(
        0,
        lambda: status.configure(
            text=f"Status : {new_state.upper()}"
        )
    )


# =========================
# CHAT
# =========================

def add_user(text):

    app.after(
        0,
        lambda: chat.add_user(text)
    )


def add_neuro(text):

    app.after(
        0,
        lambda: chat.add_neuro(text)
    )


# =========================
# ANIMATION
# =========================

def animate():

    orb.animate()

    app.after(
        30,
        animate
    )


# =========================
# SAFE SPEAK
# =========================

def speak(text):



    assistant.speak(text)


# =========================
# STARTUP
# =========================

def startup():

    set_state("starting")

    greeting = "Hello Rehmat. I'm online and ready."

    add_neuro(greeting)

    print("🔊 Startup:", greeting)

    speak(greeting)

    set_state("idle")


# =========================
# ASSISTANT
# =========================

def assistant_thread():

    startup()

    while True:

        set_state("idle")

        text = assistant.listen()

        if not text:
            continue

        if not assistant.wake_detected(text):
            continue

        set_state("speaking")

        add_neuro("Yes?")

        print("🔊 Speaking: Yes?")

        speak("Yes?")

        while True:

            set_state("listening")

            command = assistant.listen()

            if not command:
                break

            add_user(command)

            if command.lower() in [

                "bye",
                "goodbye",
                "sleep",
                "go to sleep",
                "stop listening"

            ]:

                goodbye = "Alright. Going back to sleep."

                add_neuro(goodbye)

                set_state("speaking")

                print("🔊 Speaking:", goodbye)

                speak(goodbye)

                break

            set_state("thinking")

            reply = assistant.think(command)

            print(f"🧠 Reply: {reply}")

            add_neuro(reply)

            set_state("speaking")

            print("🔊 Sending reply to TTS...")

            speak(reply)

            print("✅ Finished speaking.")

        set_state("idle")


# =========================
# START
# =========================

thread = threading.Thread(
    target=assistant_thread,
    daemon=True
)

thread.start()

animate()

app.mainloop()