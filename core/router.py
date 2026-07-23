class Router:
    
    def __init__(self):

        self.routes = {

            "memory": [
                "remember",
                "forget",
                "my name",
                "my birthday",
                "my goal",
                "i like"
            ],

            "system": [
                "shutdown",
                "restart",
                "exit",
                "quit",
                "sleep",
                "wake"
            ],

            "desktop": [
                "open",
                "close",
                "launch",
                "start"
            ],

            "browser": [
                "search",
                "google",
                "youtube",
                "website"
            ]

        }

    # ==========================================

    def route(self, command):

        text = command.lower()

        # ---------- MEMORY ----------

        for keyword in self.routes["memory"]:

            if keyword in text:

                return "memory"

        # ---------- SYSTEM ----------

        for keyword in self.routes["system"]:

            if keyword in text:

                return "system"

        # ---------- DESKTOP ----------

        for keyword in self.routes["desktop"]:

            if keyword in text:

                return "desktop"

        # ---------- BROWSER ----------

        for keyword in self.routes["browser"]:

            if keyword in text:

                return "browser"

        # ---------- DEFAULT ----------

        return "brain"