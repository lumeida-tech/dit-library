from features.users.models import User


class UserService:
    def register(self, email: str, password: str, **fields) -> User:
        raise NotImplementedError

    def get_by_id(self, user_id: str) -> User:
        raise NotImplementedError

    def list_users(self, role: str = None, search: str = None):
        raise NotImplementedError

    def update(self, user: User, **fields) -> User:
        raise NotImplementedError

    def delete(self, user: User) -> None:
        raise NotImplementedError
