from piccolo.columns import Timestamptz, UUID, Varchar
from piccolo.table import Table


class Loan(Table, tablename="loans"):
    id         = UUID(primary_key=True)
    user_id    = Varchar(length=36, index=True)   # référence vers users service
    book_id    = Varchar(length=36, index=True)   # référence vers books service
    created_at = Timestamptz(auto_now_add=True)
    # Ajouter ici les colonnes nécessaires pour l'exercice (statut, date retour, etc.)
