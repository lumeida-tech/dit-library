import base64
from litestar.types import ASGIApp, Receive, Scope, Send

_EXPECTED = base64.b64encode(b"dit-library:libraryM2@2026").decode()


class DocsBasicAuthMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "http" and scope["path"].startswith("/docs"):
            headers = dict(scope.get("headers", []))
            auth = headers.get(b"authorization", b"").decode()
            if not auth.startswith("Basic ") or auth[6:] != _EXPECTED:
                await send({
                    "type": "http.response.start",
                    "status": 401,
                    "headers": [
                        (b"www-authenticate", b'Basic realm="DIT Library Docs"'),
                        (b"content-type", b"text/plain"),
                    ],
                })
                await send({"type": "http.response.body", "body": b"Unauthorized"})
                return
        await self.app(scope, receive, send)
