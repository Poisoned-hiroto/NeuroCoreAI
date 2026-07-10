import speech_recognition as sr
import pyttsx3


class Voice:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        # Better noise handling
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 1.0


    def listen(self):

        try:

            with sr.Microphone() as source:

                print("\nListening...")

                # Learn room noise
                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=1.5
                )

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=5
                )

            text = self.recognizer.recognize_google(
                audio
            )

            print(
                "You said:",
                text
            )

            return text.lower()


        except sr.WaitTimeoutError:

            return ""


        except sr.UnknownValueError:

            print(
                "Didn't understand"
            )

            return ""


        except Exception as e:

            print(
                "Listen Error:",
                e
            )

            return ""


    def speak(self, text):

        try:

            print(
                "Neuro speaking:",
                text
            )

            engine = pyttsx3.init()

            engine.setProperty(
                "rate",
                165
            )

            engine.setProperty(
                "volume",
                1
            )

            voices = engine.getProperty(
                "voices"
            )

            # usually female/smoother voice
            if len(voices) > 1:

                engine.setProperty(
                    "voice",
                    voices[1].id
                )

            engine.say(
                str(text)
            )

            engine.runAndWait()

            engine.stop()


        except Exception as e:

            print(
                "Speak Error:",
                e
            )