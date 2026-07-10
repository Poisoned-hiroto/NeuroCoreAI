from ollama import chat


class Brain:

    def ask(self, prompt):

        try:

            response = chat(

                model="llama3",

                messages=[

                    {
                        "role":"system",

                        "content":"""
You are NeuroCoreAI.

Rules:

- Speak naturally
- Keep replies short
- Use memories only if relevant
- Never dump stored memories
- Never act like a database
- If user asks simple things, answer directly
- Be conversational
"""
                    },

                    {
                        "role":"user",
                        "content":prompt
                    }
                ]
            )

            return response["message"]["content"]

        except Exception as e:

            print(
                "Brain Error:",
                e
            )

            return "My brain had a problem."