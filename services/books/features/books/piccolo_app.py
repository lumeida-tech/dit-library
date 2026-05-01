from piccolo.conf.apps import AppConfig
from features.books.tables import Book

APP_CONFIG = AppConfig(
    app_name="books",
    migrations_folder_path="features/books/migrations",
    table_classes=[Book],
)
