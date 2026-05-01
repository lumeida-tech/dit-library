from pydantic import BaseModel


class LoanCreate(BaseModel):
    user_id: str
    book_id: str
    # Ajouter ici les champs nécessaires pour l'exercice


class LoanUpdate(BaseModel):
    # Ajouter ici les champs nécessaires pour l'exercice (ex: statut, date retour)
    pass


class LoanResponse(BaseModel):
    id:         str
    user_id:    str
    book_id:    str
    created_at: str
    # Ajouter ici les champs nécessaires pour l'exercice
