from features.loans.schemas import LoanCreate, LoanUpdate, LoanResponse


class LoanService:
    async def list_loans(self, user_id: str | None = None) -> list[LoanResponse]:
        raise NotImplementedError

    async def get_by_id(self, loan_id: str) -> LoanResponse:
        raise NotImplementedError

    async def create(self, data: LoanCreate) -> LoanResponse:
        raise NotImplementedError

    async def update(self, loan_id: str, data: LoanUpdate) -> LoanResponse:
        raise NotImplementedError

    async def delete(self, loan_id: str) -> None:
        raise NotImplementedError
