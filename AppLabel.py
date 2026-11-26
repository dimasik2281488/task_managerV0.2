import tkinter as tk


class AppLabel(tk.Label):
    """Надпись приложения (наследник tk.Label)."""

    def __init__(self, master, text="", size=11, bold=False, **kwargs):
        super().__init__(
            master, text=text, bg="#1e1e2e", fg="#ffffff",
            font=("Arial", size, "bold" if bold else "normal"), **kwargs,
        )
