from pydantic import BaseModel


class BookCreate(BaseModel):
    # Ajouter ici les champs nécessaires pour l'exercice
    pass


class BookUpdate(BaseModel):
    # Ajouter ici les champs nécessaires pour l'exercice
    pass


class BookResponse(BaseModel):
    id:         str
    created_at: str
    # Ajouter ici les champs nécessaires pour l'exercice
