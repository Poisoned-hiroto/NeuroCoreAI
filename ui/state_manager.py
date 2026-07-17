class StateManager:
    
    def __init__(self):

        self.state = "idle"

    def set(self, state):

        self.state = state

    def get(self):

        return self.state

    def is_idle(self):

        return self.state == "idle"

    def is_listening(self):

        return self.state == "listening"

    def is_thinking(self):

        return self.state == "thinking"

    def is_speaking(self):

        return self.state == "speaking"