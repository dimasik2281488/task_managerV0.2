import tkinter as tk
from tkinter import messagebox

from AppButton import AppButton
from AppEntry import AppEntry
from AppLabel import AppLabel
from AppListbox import AppListbox


class Interface:
    """Прослойка к tkinter: окно и виджеты, без бизнес-логики."""

    def __init__(self, title="Task Manager v0.2.0"):
        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry("620x560")
        self.root.minsize(520, 480)
        self.root.configure(bg="#1e1e2e")

        self.on_create = self.on_edit = self.on_delete = None
        self.on_toggle = self.on_select = None

    def build(self):
        """Создаёт все виджеты окна."""
        AppLabel(self.root, "Task Manager v0.2.0", size=18, bold=True).pack(pady=10)

        form = tk.Frame(self.root, bg="#1e1e2e")
        form.pack(fill="x", padx=15)
        form.columnconfigure(1, weight=1)

        self.title_entry = AppEntry(form)
        self.description_entry = AppEntry(form)
        self.author_entry = AppEntry(form)
        rows = [("Название", self.title_entry),
                ("Описание", self.description_entry),
                ("Автор", self.author_entry)]
        for row, (text, entry) in enumerate(rows):
            AppLabel(form, text).grid(row=row, column=0, sticky="w", pady=3)
            entry.grid(row=row, column=1, sticky="ew", padx=8, pady=3, ipady=3)

        self.listbox = AppListbox(self.root)
        self.listbox.pack(fill="both", expand=True, padx=15, pady=10)
        self.listbox.bind("<<ListboxSelect>>", lambda e: self._select())

        buttons = tk.Frame(self.root, bg="#1e1e2e")
        buttons.pack(fill="x", padx=15, pady=(0, 8))
        AppButton(buttons, "+ Новая", lambda: self.on_create()).pack(side="left")
        AppButton(buttons, "Сохранить", lambda: self.on_edit(), "#7a5af8").pack(side="left", padx=6)
        AppButton(buttons, "Выполнено", lambda: self.on_toggle(), "#2e9d5b").pack(side="left")
        AppButton(buttons, "Удалить", lambda: self.on_delete(), "#d64545").pack(side="left", padx=6)
        AppButton(buttons, "Выход", self.root.destroy, "#555570").pack(side="right")

        self.status_label = AppLabel(self.root, "", size=10)
        self.status_label.pack(pady=(0, 8))

    def _select(self):
        if self.on_select:
            self.on_select()

    def get_input(self):
        """Возвращает данные формы словарём."""
        return {
            "title": self.title_entry.get_value(),
            "description": self.description_entry.get_value(),
            "author": self.author_entry.get_value(),
        }

    def set_input(self, title="", description="", author=""):
        self.title_entry.set_value(title)
        self.description_entry.set_value(description)
        self.author_entry.set_value(author)

    def show_tasks(self, tasks):
        """Показывает задачи и статистику."""
        self.listbox.show_tasks(tasks)
        done = sum(1 for t in tasks if t.is_done)
        self.status_label.config(text=f"Всего: {len(tasks)} | Выполнено: {done}")

    def get_selected_id(self):
        return self.listbox.get_selected_id()

    def ask_confirm(self, message):
        """Окно подтверждения. Возвращает True/False."""
        return messagebox.askyesno("Подтверждение", message)

    def show_message(self, message):
        messagebox.showwarning("Внимание", message)

    def run(self):
        self.root.mainloop()
