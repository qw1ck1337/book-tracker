import tkinter as tk
from tkinter import ttk, messagebox
from book_manager import BookManager

class BookTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Tracker — Трекер прочитанных книг")
        self.root.geometry("800x600")
        self.root.resizable(True, True)

        # Инициализация менеджера книг
        self.book_manager = BookManager()

        # Создание интерфейса
        self.create_input_frame()
        self.create_filter_frame()
        self.create_books_list_frame()
        self.create_stats_frame()

        # Загрузка данных
        self.refresh_book_list()
        self.update_stats()
        self.update_genre_filter()

    def create_input_frame(self):
        """Форма для добавления новой книги"""
        input_frame = tk.LabelFrame(self.root, text="Добавить книгу", padx=10, pady=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        # Название
        tk.Label(input_frame, text="Название:").grid(row=0, column=0, sticky="w", pady=2)
        self.title_entry = tk.Entry(input_frame, width=30)
        self.title_entry.grid(row=0, column=1, padx=5, pady=2)

        # Автор
        tk.Label(input_frame, text="Автор:").grid(row=1, column=0, sticky="w", pady=2)
        self.author_entry = tk.Entry(input_frame, width=30)
        self.author_entry.grid(row=1, column=1, padx=5, pady=2)

        # Жанр
        tk.Label(input_frame, text="Жанр:").grid(row=2, column=0, sticky="w", pady=2)
        self.genre_entry = tk.Entry(input_frame, width=30)
        self.genre_entry.grid(row=2, column=1, padx=5, pady=2)

        # Количество страниц
        tk.Label(input_frame, text="Страниц:").grid(row=3, column=0, sticky="w", pady=2)
        self.pages_entry = tk.Entry(input_frame, width=30)
        self.pages_entry.grid(row=3, column=1, padx=5, pady=2)

        # Кнопка добавления
        self.add_btn = tk.Button(input_frame, text="➕ Добавить книгу", command=self.add_book,
                                  bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.add_btn.grid(row=4, column=0, columnspan=2, pady=10)

    def create_filter_frame(self):
        """Блок фильтрации"""
        filter_frame = tk.LabelFrame(self.root, text="Фильтрация", padx=10, pady=10)
        filter_frame.pack(fill="x", padx=10, pady=5)

        # Фильтр по жанру
        tk.Label(filter_frame, text="Жанр:").grid(row=0, column=0, sticky="w", padx=5)
        self.genre_filter_var = tk.StringVar()
        self.genre_filter_combo = ttk.Combobox(filter_frame, textvariable=self.genre_filter_var,
                                                width=20, state="readonly")
        self.genre_filter_combo.grid(row=0, column=1, padx=5)
        self.genre_filter_combo.bind("<<ComboboxSelected>>", lambda e: self.refresh_book_list())

        # Фильтр по страницам (больше N)
        tk.Label(filter_frame, text="Страниц больше:").grid(row=0, column=2, sticky="w", padx=5)
        self.pages_filter_entry = tk.Entry(filter_frame, width=10)
        self.pages_filter_entry.grid(row=0, column=3, padx=5)
        self.pages_filter_entry.bind("<KeyRelease>", lambda e: self.refresh_book_list())

        # Кнопка сброса фильтров
        reset_btn = tk.Button(filter_frame, text="Сбросить фильтры", command=self.reset_filters,
                              bg="#FF9800", fg="white")
        reset_btn.grid(row=0, column=4, padx=10)

    def create_books_list_frame(self):
        """Таблица со списком книг"""
        list_frame = tk.LabelFrame(self.root, text="Список книг", padx=10, pady=10)
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Создание таблицы (Treeview)
        columns = ("Название", "Автор", "Жанр", "Страниц")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)

        # Настройка заголовков
        self.tree.heading("Название", text="Название")
        self.tree.heading("Автор", text="Автор")
        self.tree.heading("Жанр", text="Жанр")
        self.tree.heading("Страниц", text="Страниц")

        # Настройка ширины колонок
        self.tree.column("Название", width=250)
        self.tree.column("Автор", width=150)
        self.tree.column("Жанр", width=120)
        self.tree.column("Страниц", width=80)

        # Скроллбар
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_stats_frame(self):
        """Блок статистики"""
        self.stats_frame = tk.LabelFrame(self.root, text="Статистика", padx=10, pady=5)
        self.stats_frame.pack(fill="x", padx=10, pady=5)

        self.stats_label = tk.Label(self.stats_frame, text="", font=("Arial", 10))
        self.stats_label.pack()

    def update_genre_filter(self):
        """Обновляет список жанров в фильтре"""
        genres = self.book_manager.get_unique_genres()
        genres.insert(0, "Все жанры")
        self.genre_filter_combo['values'] = genres
        if not self.genre_filter_var.get():
            self.genre_filter_var.set("Все жанры")

    def refresh_book_list(self):
        """Обновляет список книг в таблице с учётом фильтров"""
        # Очищаем таблицу
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Получаем отфильтрованные книги
        genre_filter = self.genre_filter_var.get()
        if genre_filter == "Все жанры" or not genre_filter:
            genre_filter = None

        pages_filter = self.pages_filter_entry.get()

        books = self.book_manager.get_all_books()

        # Применяем фильтры
        if genre_filter:
            books = self.book_manager.filter_by_genre(genre_filter)
        if pages_filter:
            books = self.book_manager.filter_by_min_pages(pages_filter)

        # Заполняем таблицу
        for book in books:
            self.tree.insert("", "end", values=(
                book["title"],
                book["author"],
                book["genre"],
                book["pages"]
            ))

        self.update_stats()

    def update_stats(self):
        """Обновляет статистику"""
        stats = self.book_manager.get_stats()
        visible_count = len(self.tree.get_children())
        self.stats_label.config(
            text=f"📚 Всего книг в библиотеке: {stats['total']} | "
                 f"📖 Отображается: {visible_count} | "
                 f"📄 Всего страниц: {stats['total_pages']} | "
                 f"📊 Среднее: {stats['avg_pages']} стр./книга"
        )

    def reset_filters(self):
        """Сбрасывает все фильтры"""
        self.genre_filter_var.set("Все жанры")
        self.pages_filter_entry.delete(0, tk.END)
        self.refresh_book_list()

    def add_book(self):
        """Добавляет новую книгу"""
        title = self.title_entry.get()
        author = self.author_entry.get()
        genre = self.genre_entry.get()
        pages = self.pages_entry.get()

        success, message = self.book_manager.add_book(title, author, genre, pages)

        if success:
            messagebox.showinfo("Успех", message)
            # Очищаем поля
            self.title_entry.delete(0, tk.END)
            self.author_entry.delete(0, tk.END)
            self.genre_entry.delete(0, tk.END)
            self.pages_entry.delete(0, tk.END)
            # Обновляем интерфейс
            self.update_genre_filter()
            self.refresh_book_list()
        else:
            messagebox.showerror("Ошибка", message)


if __name__ == "__main__":
    root = tk.Tk()
    app = BookTrackerApp(root)
    root.mainloop()