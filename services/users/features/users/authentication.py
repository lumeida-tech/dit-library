from rest_framework_simplejwt.authentication import JWTAuthentication


class CookieJWTAuthentication(JWTAuthentication):
    """Lit le JWT depuis le cookie HTTP-only au lieu du header Authorization."""

    def authenticate(self, request):
        token = request.COOKIES.get("access_token")
        if not token:
            return None
        validated = self.get_validated_token(token)
        return self.get_user(validated), validated
