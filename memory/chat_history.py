import json
import os


class ChatHistory:

    def __init__(self):

        self.file = "memory/chat_history.json"

        if not os.path.exists(self.file):

            with open(self.file, "w") as f:

                json.dump([], f)

    # =========================
    # LOAD
    # =========================

    def load(self):

        try:

            with open(self.file, "r") as f:

                return json.load(f)

        except:

            return []

    # =========================
    # SAVE
    # =========================

    def save(self, user, bot):

        history = self.load()

        history.append({

            "user": user,

            "bot": bot

        })

        # Keep only the latest 20 conversations
        history = history[-20:]

        with open(self.file, "w") as f:

            json.dump(

                history,

                f,

                indent=4

            )

    # =========================
    # CLEAR
    # =========================

    def clear(self):

        with open(self.file, "w") as f:

            json.dump([], f)