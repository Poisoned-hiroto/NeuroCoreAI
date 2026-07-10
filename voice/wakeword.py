from wakeword import WakeWord

wake = WakeWord()

while True:

    if wake.detect():

        voice.speak(
            "Greetings"
        )

        command = voice.listen()

        reply = brain.ask(command)