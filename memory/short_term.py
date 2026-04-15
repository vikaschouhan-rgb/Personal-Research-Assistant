import json
import os

FILE = "chat_history.json"


class ShortTermMemory:

    def __init__(self):

        self.messages = []

        self.load()

    def add(self, role, content):

        self.messages.append({
            "role": role,
            "content": content
        })

        self.save()

    def get_messages(self):

        return self.messages

    def save(self):

        with open(FILE, "w") as f:

            json.dump(
                self.messages,
                f,
                indent=2
            )

    def load(self):

        if os.path.exists(FILE):

            with open(FILE, "r") as f:

                self.messages = json.load(f)