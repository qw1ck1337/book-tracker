import unittest
import os
import json
from book_manager import BookManager

class TestBookTracker(unittest.TestCase):
    def setUp(self):
        """Создаём тестовый файл перед каждым тестом"""
        self.test_file = "test_books.json"
        self.test_data = [
            {"title": "Война и мир", "author": "Толстой", "genre": "Роман", "pages": 1300},
            {"title": "Преступление и наказание", "author": "Достоевский", "genre": "Роман", "pages": 600}
        ]
        with open(self.test_file, "w", encoding="utf-8") as f:
            json.dump(self.test_data, f, ensure_ascii=False)
        self.bm = BookManager(self.test_file)

    def tearDown(self):
        """Удаляем тестовый файл после теста"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # Позитивные тесты
    def test_add_valid_book(self):
        success, msg = self.bm.add_book("1984", "Оруэлл", "Антиутопия", "328")
        self.assertTrue(success)
        self.assertEqual(len(self.bm.books), 3)

    def test_load_books(self):
        self.assertEqual(len(self.bm.books), 2)

    # Негативные тесты
    def test_add_empty_title(self):
        success, msg = self.bm.add_book("", "Оруэлл", "Роман", "300")
        self.assertFalse(success)
        self.assertIn("Название", msg)

    def test_add_invalid_pages(self):
        success, msg = self.bm.add_book("1984", "Оруэлл", "Роман", "абв")
        self.assertFalse(success)
        self.assertIn("числом", msg)

    def test_add_negative_pages(self):
        success, msg = self.bm.add_book("1984", "Оруэлл", "Роман", "-50")
        self.assertFalse(success)
        self.assertIn("положительным", msg)

    # Граничные тесты
    def test_add_zero_pages(self):
        success, msg = self.bm.add_book("Пустая книга", "Автор", "Тест", "0")
        self.assertFalse(success)

    def test_filter_by_genre(self):
        filtered = self.bm.filter_by_genre("Роман")
        self.assertEqual(len(filtered), 2)

    def test_filter_by_min_pages(self):
        filtered = self.bm.filter_by_min_pages("1000")
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0]["title"], "Война и мир")

    def test_get_unique_genres(self):
        genres = self.bm.get_unique_genres()
        self.assertEqual(genres, ["Роман"])

    def test_stats(self):
        stats = self.bm.get_stats()
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["total_pages"], 1900)
        self.assertEqual(stats["avg_pages"], 950.0)

if __name__ == "__main__":
    unittest.main()