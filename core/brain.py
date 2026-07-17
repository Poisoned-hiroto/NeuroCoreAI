from ollama import chat
from core.prompts import SYSTEM_PROMPT


class Brain:

    def __init__(self):

        self.model = "llama3"

    # =========================
    # THINK
    # =========================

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

                options={
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "num_predict": 300
                }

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