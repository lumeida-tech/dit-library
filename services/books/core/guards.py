from jose import jwt, JWTError
from litestar.connection import ASGIConnection
from litestar.handlers import BaseRouteHandler
from litestar.exceptions import NotAuthorizedException

from core.settings import settings

COOKIE_NAME = "access_token"


def _get_payload(connection: ASGIConnection) -> dict:
    token = connection.cookies.get(COOKIE_NAME)
    if not token:
        raise NotAuthorizedException("Non authentifié")
    try:
        return jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
    except JWTError:
        raise NotAuthorizedException("Token invalide ou expiré")


async def auth_guard(connection: ASGIConnection, _: BaseRouteHandler) -> None:
    _get_payload(connection)


async def admin_guard(connection: ASGIConnection, _: BaseRouteHandler) -> None:
    payload = _get_payload(connection)
    if payload.get("role") != "admin":
        raise NotAuthorizedException("Accès réservé aux administrateurs")
