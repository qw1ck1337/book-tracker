import json
import os

class BookManager:
    """Класс для управления книгами и работы с JSON"""

    def __init__(self, filename="books.json"):
        self.filename = filename
        self.books = self.load_books()

    def load_books(self):
        """Загружает книги из JSON-файла"""
        if not os.path.exists(self.filename):
            return []

        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, IOError):
            return []

    def save_books(self):
        """Сохраняет книги в JSON-файл"""
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(self.books, f, indent=4, ensure_ascii=False)
            return True
        except IOError:
            return False

    def add_book(self, title, author, genre, pages):
        """
        Добавляет новую книгу.
        Возвращает (True, сообщение) или (False, сообщение об ошибке)
        """
        # Валидация
        if not title or not title.strip():
            return False, "Название книги не может быть пустым"
        if not author or not author.strip():
            return False, "Автор не может быть пустым"
        if not genre or not genre.strip():
            return False, "Жанр не может быть пустым"

        try:
            pages_int = int(pages)
            if pages_int <= 0:
                return False, "Количество страниц должно быть положительным числом"
        except (ValueError, TypeError):
            return False, "Количество страниц должно быть числом"

        # Добавляем книгу
        book = {
            "title": title.strip(),
            "author": author.strip(),
            "genre": genre.strip(),
            "pages": pages_int
        }
        self.books.append(book)
        self.save_books()
        return True, f"Книга '{title}' добавлена!"

    def get_all_books(self):
        """Возвращает список всех книг"""
        return self.books.copy()

    def filter_by_genre(self, genre):
        """Фильтрует книги по жанру (нечувствительно к регистру)"""
        if not genre:
            return self.books
        genre_lower = genre.lower().strip()
        return [b for b in self.books if genre_lower in b["genre"].lower()]

    def filter_by_min_pages(self, min_pages):
        """Фильтрует книги, у которых страниц больше указанного значения"""
        if not min_pages:
            return self.books
        try:
            min_pages = int(min_pages)
            return [b for b in self.books if b["pages"] >= min_pages]
        except (ValueError, TypeError):
            return self.books

    def get_unique_genres(self):
        """Возвращает список уникальных жанров"""
        genres = set()
        for book in self.books:
            if book.get("genre"):
                genres.add(book["genre"])
        return sorted(list(genres))

    def get_stats(self):
        """Возвращает статистику: всего книг, страниц, среднее кол-во страниц"""
        if not self.books:
            return {"total": 0, "total_pages": 0, "avg_pages": 0}
        total_pages = sum(b["pages"] for b in self.books)
        return {
            "total": len(self.books),
            "total_pages": total_pages,
            "avg_pages": round(total_pages / len(self.books), 1)
        }