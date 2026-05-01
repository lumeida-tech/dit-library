from features.books.schemas import BookCreate, BookUpdate, BookResponse


class BookService:
    async def list_books(self) -> list[BookResponse]:
        raise NotImplementedError

    async def get_by_id(self, book_id: str) -> BookResponse:
        raise NotImplementedError

    async def create(self, data: BookCreate) -> BookResponse:
        raise NotImplementedError

    async def update(self, book_id: str, data: BookUpdate) -> BookResponse:
        raise NotImplementedError

    async def delete(self, book_id: str) -> None:
        raise NotImplementedError
