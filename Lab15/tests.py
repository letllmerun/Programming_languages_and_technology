import unittest
from main import show_statistics, add_record
from unittest.mock import patch
from io import StringIO


class AttendanceTests(unittest.TestCase):

    # Тест 1: пустой список
    def test_empty_data(self):
        with patch("sys.stdout", new=StringIO()) as output:
            show_statistics([])

        self.assertIn("Нет данных для анализа", output.getvalue())

    # Тест 2: все присутствуют
    def test_all_present(self):
        data = [
            {"student": "Алия", "status": "present"},
            {"student": "Дамир", "status": "present"}
        ]

        with patch("sys.stdout", new=StringIO()) as output:
            show_statistics(data)

        self.assertIn("100.00%", output.getvalue())

    # Тест 3: неправильный статус
    def test_invalid_status(self):
        data = []

        with patch("builtins.input", side_effect=["Алия", "9"]):
            with patch("sys.stdout", new=StringIO()) as output:
                add_record(data)

        self.assertEqual(len(data), 0)
        self.assertIn("неправильный статус", output.getvalue())


if __name__ == "__main__":
    unittest.main()