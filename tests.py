"""Автоматические тесты Task Manager (unittest)."""
import tempfile
import unittest
from pathlib import Path

from main import add_task, complete_task, get_statistics, load_tasks, save_tasks


class TaskManagerTests(unittest.TestCase):
    def test_add_and_statistics(self):
        tasks = []
        add_task(tasks, "Подготовить лабораторную", "высокий")
        add_task(tasks, "Повторить тему", "средний")
        complete_task(tasks, 1)
        self.assertEqual(get_statistics(tasks), {
            "total": 2, "completed": 1, "pending": 1, "percentage": 50.0
        })

    def test_empty_list_boundary(self):
        self.assertEqual(get_statistics([]), {
            "total": 0, "completed": 0, "pending": 0, "percentage": 0.0
        })
        with self.assertRaises(ValueError):
            complete_task([], 1)

    def test_invalid_priority(self):
        with self.assertRaises(ValueError):
            add_task([], "Некорректная задача", "срочный")

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            add_task([], "   ", "низкий")

    def test_json_round_trip(self):
        tasks = []
        add_task(tasks, "Проверить сохранение", "низкий")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tasks.json"
            save_tasks(tasks, path)
            self.assertEqual(load_tasks(path), tasks)


if __name__ == "__main__":
    unittest.main(verbosity=2)
