from ollama import chat

class Brain:

    def ask(self, message):

        response = chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": message
                }
            ]
        )

        return response["message"]["content"]