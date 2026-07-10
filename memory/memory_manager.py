import json
import os


class MemoryManager:

    def __init__(self):

        self.file="memory/memories.json"

        if not os.path.exists(self.file):

            with open(
                self.file,
                "w"
            ) as f:

                json.dump(
                    [],
                    f
                )


    def save(self,memory):

        with open(
            self.file,
            "r"
        ) as f:

            data=json.load(
                f
            )

        memory=memory.strip()

        # avoid duplicates
        if memory not in data:

            data.append(
                memory
            )

        with open(
            self.file,
            "w"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )


    def load(self):

        with open(
            self.file,
            "r"
        ) as f:

            return json.load(
                f
            )


    def retrieve(self,user_input):

        memories=self.load()

        relevant=[]

        words=user_input.lower().split()

        for memory in memories:

            memory_lower=memory.lower()

            if any(

                word in memory_lower

                for word in words

            ):

                relevant.append(
                    memory
                )


        return relevant


    def forget(self,text):

        memories=self.load()

        new=[]

        for memory in memories:

            if text.lower() not in memory.lower():

                new.append(
                    memory
                )

        with open(
            self.file,
            "w"
        ) as f:

            json.dump(
                new,
                f,
                indent=4
            )