from http import HTTPStatus
from typing import Optional
from litestar import Controller, get, post, patch, delete
from litestar.params import Parameter

from core.guards import auth_guard, admin_guard
from features.loans.schemas import LoanCreate, LoanUpdate, LoanResponse
from features.loans.service import LoanService


class LoanController(Controller):
    path = "/loans"

    def __init__(self, owner: type) -> None:
        super().__init__(owner)
        self.service = LoanService()

    @get("/", guards=[admin_guard])
    async def list_loans(
        self,
        user_id: Optional[str] = Parameter(query="user_id", default=None, required=False),
    ) -> list[LoanResponse]:
        return await self.service.list_loans(user_id=user_id)

    @get("/{loan_id:str}", guards=[auth_guard])
    async def get_loan(self, loan_id: str) -> LoanResponse:
        return await self.service.get_by_id(loan_id)

    @post("/", guards=[auth_guard], status_code=HTTPStatus.CREATED)
    async def create_loan(self, data: LoanCreate) -> LoanResponse:
        return await self.service.create(data)

    @patch("/{loan_id:str}", guards=[auth_guard])
    async def update_loan(self, loan_id: str, data: LoanUpdate) -> LoanResponse:
        return await self.service.update(loan_id, data)

    @delete("/{loan_id:str}", guards=[admin_guard], status_code=HTTPStatus.NO_CONTENT)
    async def delete_loan(self, loan_id: str) -> None:
        await self.service.delete(loan_id)
