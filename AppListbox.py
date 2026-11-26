import tkinter as tk


class AppListbox(tk.Listbox):
    """Список задач (наследник tk.Listbox). Хранит id задач по строкам."""

    def __init__(self, master, **kwargs):
        super().__init__(
            master, bg="#2a2a3d", fg="#ffffff", selectbackground="#4a6cf7",
            font=("Arial", 12), activestyle="none",
            borderwidth=0, highlightthickness=0, exportselection=False, **kwargs,
        )
        self._ids = []

    def show_tasks(self, tasks):
        self.delete(0, tk.END)
        self._ids = []
        for task in tasks:
            mark = "[x]" if task.is_done else "[ ]"
            self.insert(tk.END, f"{mark} {task.title}")
            self._ids.append(task.id)
            if task.is_done:
                self.itemconfig(tk.END, fg="#8a8aa0")

    def get_selected_id(self):
        selection = self.curselection()
        return self._ids[selection[0]] if selection else None
