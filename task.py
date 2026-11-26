from datetime import datetime


class Task:
    """Шаблон задачи."""

    STATUS_TODO = "todo"
    STATUS_DONE = "done"

    def __init__(self, title, description="", status=STATUS_TODO,
                 author="", created_at=None, id=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.author = author
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        """Преобразует задачу в словарь для сохранения в JSON."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "author": self.author,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        """Создаёт задачу из словаря."""
        return cls(
            id=data.get("id"),
            title=data.get("title", ""),
            description=data.get("description", ""),
            status=data.get("status", cls.STATUS_TODO),
            author=data.get("author", ""),
            created_at=data.get("created_at"),
        )

    def toggle(self):
        """Переключает статус задачи: todo <-> done."""
        self.status = self.STATUS_TODO if self.status == self.STATUS_DONE else self.STATUS_DONE

    @property
    def is_done(self):
        return self.status == self.STATUS_DONE
