import re


class WakeWord:

    def __init__(self):

        # Main wake words
        self.wake_words = [

            "hello",
            "hey",
            "hi",

            "hello neuro",
            "hey neuro",
            "hi neuro",

            "neuro"

        ]

        # Sleep words
        self.sleep_words = [

            "bye",
            "goodbye",
            "go to sleep",
            "sleep",
            "stop listening",
            "shutdown"

        ]

    # =====================================

    def clean(self, text):

        text = text.lower().strip()

        text = re.sub(

            r"[^\w\s]",

            "",

            text

        )

        return text

    # =====================================

    def detect(self, text):

        if not text:

            return False

        text = self.clean(text)

        for wake in self.wake_words:

            if wake == text:

                return True

        return False

    # =====================================

    def detect_sleep(self, text):

        if not text:

            return False

        text = self.clean(text)

        for sleep in self.sleep_words:

            if sleep == text:

                return True

        return False