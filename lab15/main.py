"""
Task Manager — лабораторная работа № 15.
Консольное приложение для учёта учебных задач с хранением в JSON.
Python 3.10+
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")
PRIORITIES = {"низкий", "средний", "высокий"}


def load_tasks(file_path=DATA_FILE):
    """Загружает задачи из JSON; при отсутствии файла возвращает пустой список."""
    path = Path(file_path)
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("Формат файла должен содержать список задач.")
        for task in data:
            validate_task(task)
        return data
    except (json.JSONDecodeError, OSError) as error:
        raise ValueError(f"Не удалось прочитать файл данных: {error}") from error


def save_tasks(tasks, file_path=DATA_FILE):
    """Сохраняет список задач в JSON."""
    path = Path(file_path)
    with path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def validate_task(task):
    """Проверяет структуру и допустимые значения одной задачи."""
    if not isinstance(task, dict):
        raise ValueError("Запись задачи должна быть объектом.")
    if not isinstance(task.get("title"), str) or not task["title"].strip():
        raise ValueError("Название задачи не может быть пустым.")
    if task.get("priority") not in PRIORITIES:
        raise ValueError("Неизвестный приоритет. Используйте: низкий, средний, высокий.")
    if task.get("status") not in {"выполнена", "не выполнена"}:
        raise ValueError("Неизвестный статус задачи.")


def add_task(tasks, title, priority):
    """Добавляет новую задачу и возвращает её."""
    title = title.strip()
    if not title:
        raise ValueError("Название задачи не может быть пустым.")
    if priority not in PRIORITIES:
        raise ValueError("Неизвестный приоритет. Используйте: низкий, средний, высокий.")
    task = {"title": title, "priority": priority, "status": "не выполнена"}
    tasks.append(task)
    return task


def complete_task(tasks, task_number):
    """Отмечает задачу по номеру (нумерация начинается с 1)."""
    if not isinstance(task_number, int) or not 1 <= task_number <= len(tasks):
        raise ValueError("Задачи с таким номером нет.")
    tasks[task_number - 1]["status"] = "выполнена"
    return tasks[task_number - 1]


def get_statistics(tasks):
    """Возвращает общее количество, выполненные, невыполненные и долю выполнения."""
    total = len(tasks)
    completed = sum(task["status"] == "выполнена" for task in tasks)
    pending = total - completed
    percentage = (completed / total * 100) if total else 0.0
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "percentage": percentage,
    }


def show_tasks(tasks):
    """Выводит список задач в удобном для чтения виде."""
    if not tasks:
        print("\nСписок задач пока пуст.")
        return
    print("\n" + "=" * 66)
    print(f"{'№':<4}{'Задача':<34}{'Приоритет':<14}{'Статус'}")
    print("-" * 66)
    for index, task in enumerate(tasks, start=1):
        print(f"{index:<4}{task['title'][:32]:<34}{task['priority']:<14}{task['status']}")
    print("=" * 66)


def print_statistics(tasks):
    stats = get_statistics(tasks)
    print("\nСТАТИСТИКА")
    print(f"Всего задач:       {stats['total']}")
    print(f"Выполнено:         {stats['completed']}")
    print(f"Осталось:          {stats['pending']}")
    print(f"Доля выполнения:   {stats['percentage']:.1f}%")


def read_priority():
    value = input("Приоритет (низкий/средний/высокий): ").strip().lower()
    if value not in PRIORITIES:
        raise ValueError("Некорректный приоритет.")
    return value


def main():
    try:
        tasks = load_tasks()
    except ValueError as error:
        print(f"Ошибка загрузки: {error}")
        tasks = []

    while True:
        print("""
╔══════════════════════════════════════╗
║          TASK MANAGER                ║
╠══════════════════════════════════════╣
║ 1. Показать все задачи               ║
║ 2. Добавить задачу                   ║
║ 3. Отметить задачу выполненной       ║
║ 4. Показать статистику               ║
║ 5. Сохранить и выйти                 ║
╚══════════════════════════════════════╝""")
        choice = input("Выберите действие: ").strip()
        try:
            if choice == "1":
                show_tasks(tasks)
            elif choice == "2":
                title = input("Название задачи: ")
                priority = read_priority()
                add_task(tasks, title, priority)
                print("Задача успешно добавлена.")
            elif choice == "3":
                show_tasks(tasks)
                number = int(input("Номер выполненной задачи: "))
                task = complete_task(tasks, number)
                print(f"Задача «{task['title']}» отмечена как выполненная.")
            elif choice == "4":
                print_statistics(tasks)
            elif choice == "5":
                save_tasks(tasks)
                print(f"Данные сохранены в {DATA_FILE.name}. До свидания!")
                break
            else:
                print("Ошибка: выберите пункт от 1 до 5.")
        except ValueError as error:
            print(f"Ошибка: {error}")
        except OSError as error:
            print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    main()
