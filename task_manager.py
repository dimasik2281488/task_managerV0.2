from Interface import Interface
from storage_manager import StorageManager
from task import Task


class TaskManager:
    """Фасад: связывает интерфейс и хранилище, содержит CRUD-логику."""

    def __init__(self, filename="tasks.json"):
        self.storage = StorageManager(filename)
        self.interface = Interface()
        self.interface.build()

        self.interface.on_create = self.create_task
        self.interface.on_edit = self.edit_task
        self.interface.on_delete = self.delete_task
        self.interface.on_toggle = self.toggle_status
        self.interface.on_select = self.fill_form

    def refresh(self):
        self.interface.show_tasks(self.storage.load())

    def _find(self, task_id):
        for task in self.storage.load():
            if task.id == task_id:
                return task
        return None

    def fill_form(self):
        task = self._find(self.interface.get_selected_id())
        if task:
            self.interface.set_input(task.title, task.description, task.author)

    def create_task(self):
        data = self.interface.get_input()
        if not data["title"]:
            self.interface.show_message("Введите название задачи")
            return
        self.storage.add(Task(**data))
        self.interface.set_input()
        self.refresh()

    def edit_task(self):
        task = self._find(self.interface.get_selected_id())
        if task is None:
            self.interface.show_message("Выберите задачу для редактирования")
            return
        data = self.interface.get_input()
        if not data["title"]:
            self.interface.show_message("Название не может быть пустым")
            return
        task.title = data["title"]
        task.description = data["description"]
        task.author = data["author"]
        self.storage.update(task)
        self.refresh()

    def delete_task(self):
        task_id = self.interface.get_selected_id()
        if task_id is None:
            return
        if self.interface.ask_confirm("Удалить выбранную задачу?"):
            self.storage.delete(task_id)
            self.interface.set_input()
            self.refresh()

    def toggle_status(self):
        task = self._find(self.interface.get_selected_id())
        if task is None:
            return
        task.toggle()
        self.storage.update(task)
        self.refresh()

    def run(self):
        self.refresh()
        self.interface.run()
