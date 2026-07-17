import json
import os


class MemoryManager:

    def __init__(self):

        self.file = "memory/memories.json"

        if not os.path.exists(self.file):

            with open(self.file, "w") as f:

                json.dump([], f)

    # =========================
    # LOAD
    # =========================

    def load(self):

        with open(self.file, "r") as f:

            return json.load(f)

    # =========================
    # SAVE
    # =========================

    def save(self, memory):

        memory = memory.strip()

        if not memory:
            return

        data = self.load()

        if memory not in data:

            data.append(memory)

            with open(self.file, "w") as f:

                json.dump(
                    data,
                    f,
                    indent=4
                )

    # =========================
    # RETRIEVE
    # =========================

    def retrieve(self, user_input):

        memories = self.load()

        relevant = []

        stop_words = {

            "i", "me", "my", "mine",
            "you", "your",

            "is", "am", "are", "was", "were",

            "the", "a", "an",

            "of", "to", "for", "on",
            "in", "at", "and", "or",

            "what", "who", "where",
            "when", "why", "how",

            "do", "does", "did",

            "tell", "about",

            "please"

        }

        words = [

            word.lower()

            for word in user_input.split()

            if word.lower() not in stop_words

        ]

        for memory in memories:

            memory_lower = memory.lower()

            score = 0

            for word in words:

                if word in memory_lower:

                    score += 1

            if score > 0:

                relevant.append(
                    (score, memory)
                )

        relevant.sort(reverse=True)

        return [

            memory

            for _, memory in relevant[:5]

        ]

    # =========================
    # FORGET
    # =========================

    def forget(self, text):

        text = text.lower()

        memories = self.load()

        new = [

            memory

            for memory in memories

            if text not in memory.lower()

        ]

        with open(self.file, "w") as f:

            json.dump(
                new,
                f,
                indent=4
            )