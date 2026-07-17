import customtkinter as ctk


class ChatPanel:

    def __init__(self, parent):

        self.frame = ctk.CTkScrollableFrame(
            parent,
            width=900,
            height=220
        )

        self.frame.pack(
            fill="both",
            padx=20,
            pady=(10, 20),
            expand=False
        )

    def add_user(self, text):

        bubble = ctk.CTkLabel(
            self.frame,
            text=f"👤 You\n\n{text}",
            anchor="w",
            justify="left",
            wraplength=850,
            fg_color="#2B2B2B",
            corner_radius=12,
            padx=15,
            pady=12,
            font=("Segoe UI", 15)
        )

        bubble.pack(
            fill="x",
            pady=6,
            padx=8
        )

    def add_neuro(self, text):

        bubble = ctk.CTkLabel(
            self.frame,
            text=f"🤖 Neuro\n\n{text}",
            anchor="w",
            justify="left",
            wraplength=850,
            fg_color="#1E3A5F",
            corner_radius=12,
            padx=15,
            pady=12,
            font=("Segoe UI", 15)
        )

        bubble.pack(
            fill="x",
            pady=6,
            padx=8
        )

    def clear(self):

        for widget in self.frame.winfo_children():
            widget.destroy()