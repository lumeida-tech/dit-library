from http import HTTPStatus
from litestar import Controller, get, post, patch, delete

from core.guards import auth_guard, admin_guard
from features.books.schemas import BookCreate, BookUpdate, BookResponse
from features.books.service import BookService


class BookController(Controller):
    path = "/books"

    def __init__(self, owner: type) -> None:
        super().__init__(owner)
        self.service = BookService()

    @get("/", guards=[auth_guard])
    async def list_books(self) -> list[BookResponse]:
        return await self.service.list_books()

    @get("/{book_id:str}", guards=[auth_guard])
    async def get_book(self, book_id: str) -> BookResponse:
        return await self.service.get_by_id(book_id)

    @post("/", guards=[admin_guard], status_code=HTTPStatus.CREATED)
    async def create_book(self, data: BookCreate) -> BookResponse:
        return await self.service.create(data)

    @patch("/{book_id:str}", guards=[admin_guard])
    async def update_book(self, book_id: str, data: BookUpdate) -> BookResponse:
        return await self.service.update(book_id, data)

    @delete("/{book_id:str}", guards=[admin_guard], status_code=HTTPStatus.NO_CONTENT)
    async def delete_book(self, book_id: str) -> None:
        await self.service.delete(book_id)
