from ollama import chat
from core.prompts import SYSTEM_PROMPT


class Brain:

    # ==========================================
    # INIT
    # ==========================================

    def __init__(self):

        self.model = "llama3"

        self.options = {
            "temperature": 0.7,
            "top_p": 0.9,
            "num_predict": 300
        }

    # ==========================================
    # ASK LLM
    # ==========================================

    def ask(self, prompt):

        try:

            response = chat(

                model=self.model,

                messages=[

                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },

                    {
                        "role": "user",
                        "content": prompt
                    }

                ],

                options=self.options,

                keep_alive="30m"

            )

            reply = response["message"]["content"].strip()

            if not reply:

                return "I'm not sure how to answer that."

            return reply

        except Exception as e:

            print(f"🧠 Brain Error: {e}")

            return (
                "Sorry Rehmat, something went wrong while I was thinking."
            )

    # ==========================================
    # MODEL
    # ==========================================

    def set_model(self, model):

        self.model = model

        print(f"🧠 Brain Model -> {self.model}")

    def get_model(self):

        return self.model

    def available_models(self):

        return [

            "llama3",

            "deepseek",

            "qwen",

            "gemma",

            "phi",

            "mistral"

        ]

    # ==========================================
    # OPTIONS
    # ==========================================

    def set_temperature(self, value):

        self.options["temperature"] = value

    def set_top_p(self, value):

        self.options["top_p"] = value

    def set_max_tokens(self, value):

        self.options["num_predict"] = value

    def reset_options(self):

        self.options = {

            "temperature": 0.7,

            "top_p": 0.9,

            "num_predict": 300

        }

    # ==========================================
    # RELOAD
    # ==========================================

    def reload(self):

        print("🔄 Reloading Brain...")

        self.reset_options()

    # ==========================================
    # HEALTH CHECK
    # ==========================================

    def is_alive(self):

        try:

            chat(

                model=self.model,

                messages=[
                    {
                        "role": "user",
                        "content": "Hello"
                    }
                ],

                keep_alive="5m"

            )

            return True

        except Exception as e:

            print(f"🧠 Ollama Offline: {e}")

            return False

    # ==========================================
    # VERSION
    # ==========================================

    def version(self):

        return "Brain v1.0"

    # ==========================================
    # INFO
    # ==========================================

    def info(self):

        return {

            "model": self.model,

            "temperature": self.options["temperature"],

            "top_p": self.options["top_p"],

            "max_tokens": self.options["num_predict"],

            "version": self.version()

        }