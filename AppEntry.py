import tkinter as tk


class AppEntry(tk.Entry):
    """Поле ввода приложения (наследник tk.Entry)."""

    def __init__(self, master, **kwargs):
        super().__init__(
            master, bg="#2a2a3d", fg="#ffffff", insertbackground="#ffffff",
            font=("Arial", 11), relief="flat", **kwargs,
        )

    def get_value(self):
        return self.get().strip()

    def set_value(self, value):
        self.delete(0, tk.END)
        self.insert(0, value)

    def clear(self):
        self.delete(0, tk.END)
