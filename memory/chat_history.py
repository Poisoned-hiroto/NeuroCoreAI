import json
import os


class ChatHistory:

    def __init__(self):

        self.file = "memory/chat_history.json"

        if not os.path.exists(self.file):

            with open(self.file, "w") as f:
                json.dump([], f)


    def save(self, user, bot):

        history = self.load()

        history.append(
            {
                "user": user,
                "bot": bot
            }
        )

        # keep only recent chats
        history = history[-10:]

        with open(self.file, "w") as f:

            json.dump(
                history,
                f,
                indent=4
            )


    def load(self):

        with open(self.file, "r") as f:

            return json.load(f)