from piccolo.conf.apps import AppConfig
from features.loans.tables import Loan

APP_CONFIG = AppConfig(
    app_name="loans",
    migrations_folder_path="features/loans/migrations",
    table_classes=[Loan],
)
