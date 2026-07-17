import math


class Orb:

    def __init__(self, canvas):

        self.canvas = canvas

        self.cx = 350
        self.cy = 175

        self.base_radius = 60
        self.pulse = 0

        self.state = "idle"

        self.aura1 = canvas.create_oval(
            0, 0, 0, 0,
            outline="",
            width=2
        )

        self.aura2 = canvas.create_oval(
            0, 0, 0, 0,
            outline="",
            width=2
        )

        self.aura3 = canvas.create_oval(
            0, 0, 0, 0,
            outline="",
            width=2
        )

        self.core = canvas.create_oval(
            0, 0, 0, 0,
            fill="#4da6ff",
            outline=""
        )

    # =========================

    def set_state(self, state):

        self.state = state

    # =========================

    def animate(self):

        settings = {

            "idle": {
                "speed": 1,
                "boost": 5,
                "color": "#4da6ff"
            },

            "starting": {
                "speed": 2,
                "boost": 12,
                "color": "#00d4ff"
            },

            "listening": {
                "speed": 4,
                "boost": 18,
                "color": "#00ffaa"
            },

            "thinking": {
                "speed": 8,
                "boost": 28,
                "color": "#bb66ff"
            },

            "speaking": {
                "speed": 6,
                "boost": 22,
                "color": "#ffaa00"
            }

        }

        config = settings.get(
            self.state,
            settings["idle"]
        )

        self.pulse += 0.05 * config["speed"]

        size = self.base_radius + (
            math.sin(self.pulse)
            * config["boost"]
        )

        waves = [

            size + 25,
            size + 50,
            size + 75

        ]

        for aura, radius in zip(

            [self.aura1,
             self.aura2,
             self.aura3],

            waves

        ):

            self.canvas.coords(

                aura,

                self.cx - radius,
                self.cy - radius,

                self.cx + radius,
                self.cy + radius

            )

            self.canvas.itemconfig(

                aura,

                outline=config["color"]

            )

        self.canvas.coords(

            self.core,

            self.cx - size,
            self.cy - size,

            self.cx + size,
            self.cy + size

        )

        self.canvas.itemconfig(

            self.core,

            fill=config["color"]

        )