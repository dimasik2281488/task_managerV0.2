import json
import os

from task import Task


class StorageManager:
    """Хранение задач в JSON: load, save, add, update, delete."""

    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def load(self):
        """Возвращает список объектов Task."""
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
        if not isinstance(data, list):
            return []
        return [Task.from_dict(item) for item in data]

    def save(self, tasks):
        """Сохраняет список задач в файл."""
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump([task.to_dict() for task in tasks], file,
                      ensure_ascii=False, indent=4)

    def add(self, task):
        """Добавляет задачу, назначая ей новый id."""
        tasks = self.load()
        task.id = max((t.id or 0 for t in tasks), default=0) + 1
        tasks.append(task)
        self.save(tasks)
        return task

    def update(self, task):
        """Обновляет задачу с тем же id. Возвращает True, если нашли."""
        tasks = self.load()
        for index, current in enumerate(tasks):
            if current.id == task.id:
                tasks[index] = task
                self.save(tasks)
                return True
        return False

    def delete(self, task_id):
        """Удаляет задачу по id. Возвращает True, если удалили."""
        tasks = self.load()
        remaining = [t for t in tasks if t.id != task_id]
        if len(remaining) == len(tasks):
            return False
        self.save(remaining)
        return True
