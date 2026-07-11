import speech_recognition as sr
import pyttsx3
import threading


class Voice:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        # Better microphone settings
        self.recognizer.energy_threshold = 500
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8

        # Initialize TTS only once
        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", 165)
        self.engine.setProperty("volume", 1.0)

        voices = self.engine.getProperty("voices")

        if len(voices) > 1:
            self.engine.setProperty("voice", voices[1].id)

        # Prevent simultaneous speaking
        self.lock = threading.Lock()


    def listen(self):

        try:

            with sr.Microphone() as source:

                print("\n🎤 Listening...")

                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.8
                )

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=6
                )

            print("🧠 Recognizing...")

            text = self.recognizer.recognize_google(audio)

            print(f"✅ You said: {text}")

            return text.lower()

        except sr.WaitTimeoutError:

            return ""

        except sr.UnknownValueError:

            print("🤔 Didn't understand.")

            return ""

        except sr.RequestError:

            print("🌐 Google Speech API unavailable.")

            return ""

        except Exception as e:

            print("Voice Error:", e)

            return ""


    def speak(self, text):

        with self.lock:

            try:

                print(f"🗣 Neuro: {text}")

                self.engine.stop()

                self.engine.say(str(text))

                self.engine.runAndWait()

            except Exception as e:

                print("Speak Error:", e)