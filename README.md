# Менеджер задач v0.2.0

Приложение на Python + tkinter, переработанное в модульную архитектуру с полным CRUD и отделением логики от интерфейса.

## Запуск

```
python main.py
```

Данные хранятся в `tasks.json` рядом с программой.

## Структура

| Файл | Класс | Назначение |
|------|-------|-----------|
| `task.py` | `Task` | Шаблон задачи: `id`, `title`, `description`, `status`, `author`, `created_at`; методы `to_dict()` / `from_dict()` |
| `storage_manager.py` | `StorageManager` | Работа с JSON: `load`, `save`, `add`, `update`, `delete` |
| `AppButton.py`, `AppLabel.py`, `AppEntry.py`, `AppListbox.py` | `App*` | Компоненты — наследники tk-виджетов |
| `Interface.py` | `Interface` | Прослойка к tkinter: `build`, `get_input`, `show_tasks`, `ask_confirm` |
| `task_manager.py` | `TaskManager` | Фасад: `create_task`, `edit_task`, `delete_task`, `toggle_status`, `run` |
| `main.py` | — | Точка входа |

## Поток данных

```
main.py -> TaskManager -> Interface -> App* -> tkinter
                      \-> StorageManager -> tasks.json (Task <-> dict)
```

`Interface` ничего не знает о хранилище, `StorageManager` ничего не знает об интерфейсе. Их связывает только `TaskManager`.

## Как пользоваться

- **+ Новая** — создать задачу из полей формы.
- Клик по задаче — поля заполняются её данными; изменить и нажать **Сохранить**.
- **Выполнено** — переключить статус.
- **Удалить** — удалить после подтверждения.

## Проверка

Создайте задачи, закройте приложение и запустите снова — данные сохранены.
