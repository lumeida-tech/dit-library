from piccolo.columns import Timestamptz, UUID
from piccolo.table import Table


class Book(Table, tablename="books"):
    id         = UUID(primary_key=True)
    created_at = Timestamptz(auto_now_add=True)
    # Ajouter ici les colonnes nécessaires pour l'exercice
