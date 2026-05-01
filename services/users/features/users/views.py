from django.conf import settings as django_settings
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.viewsets import ViewSet
from rest_framework_simplejwt.tokens import RefreshToken

from features.users.models import User
from features.users.permissions import IsAdmin
from features.users.serializers import RegisterSerializer, UpdateProfileSerializer, UserSerializer
from features.users.services import UserService

service = UserService()

COOKIE_ACCESS  = "access_token"
COOKIE_REFRESH = "refresh_token"
IS_PROD        = getattr(django_settings, "APP_ENV", "development") == "production"


def _set_auth_cookies(response: Response, refresh: RefreshToken) -> Response:
    opts = dict(httponly=True, secure=IS_PROD, samesite="Lax", path="/")
    response.set_cookie(COOKIE_ACCESS,  str(refresh.access_token), max_age=86400,    **opts)
    response.set_cookie(COOKIE_REFRESH, str(refresh),              max_age=86400 * 7, **opts)
    return response


def _clear_auth_cookies(response: Response) -> Response:
    response.delete_cookie(COOKIE_ACCESS,  path="/")
    response.delete_cookie(COOKIE_REFRESH, path="/")
    return response


class AuthViewSet(ViewSet):
    """Endpoints publics — register, login, refresh, logout."""

    @action(detail=False, methods=["post"], permission_classes=[AllowAny],
            throttle_classes=[ScopedRateThrottle], throttle_scope="auth_register")
    def register(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = service.register(**serializer.validated_data)
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["post"], permission_classes=[AllowAny],
            throttle_classes=[ScopedRateThrottle], throttle_scope="auth_login")
    def login(self, request):
        email    = request.data.get("email", "")
        password = request.data.get("password", "")
        user     = User.objects.filter(email=email, is_active=True).first()
        if not user or not user.check_password(password):
            return Response({"message": "Identifiants invalides."}, status=status.HTTP_401_UNAUTHORIZED)
        refresh  = RefreshToken.for_user(user)
        response = Response(UserSerializer(user).data)
        return _set_auth_cookies(response, refresh)

    @action(detail=False, methods=["post"], permission_classes=[AllowAny])
    def refresh(self, request):
        token = request.COOKIES.get(COOKIE_REFRESH)
        if not token:
            return Response({"message": "Token manquant."}, status=status.HTTP_401_UNAUTHORIZED)
        try:
            refresh  = RefreshToken(token)
            response = Response({"message": "Token renouvelé."})
            return _set_auth_cookies(response, refresh)
        except Exception:
            return Response({"message": "Token invalide ou expiré."}, status=status.HTTP_401_UNAUTHORIZED)

    @action(detail=False, methods=["post"], permission_classes=[IsAuthenticated])
    def logout(self, request):
        token = request.COOKIES.get(COOKIE_REFRESH)
        try:
            RefreshToken(token).blacklist()
        except Exception:
            pass
        response = Response({"message": "Déconnecté."})
        return _clear_auth_cookies(response)

    @action(detail=False, methods=["get", "patch"], permission_classes=[IsAuthenticated])
    def me(self, request):
        if request.method == "GET":
            return Response(UserSerializer(request.user).data)
        serializer = UpdateProfileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = service.update(request.user, **serializer.validated_data)
        return Response(UserSerializer(user).data)


class UserViewSet(ViewSet):
    """Endpoints admin — gestion de tous les utilisateurs."""

    permission_classes = [IsAuthenticated, IsAdmin]

    def list(self, request):
        users = service.list_users(
            role=request.query_params.get("role"),
            search=request.query_params.get("search"),
        )
        return Response(UserSerializer(users, many=True).data)

    def retrieve(self, request, pk=None):
        user = service.get_by_id(pk)
        return Response(UserSerializer(user).data)

    def partial_update(self, request, pk=None):
        user       = service.get_by_id(pk)
        serializer = UpdateProfileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = service.update(user, **serializer.validated_data)
        return Response(UserSerializer(user).data)

    def destroy(self, request, pk=None):
        user = service.get_by_id(pk)
        service.delete(user)
        return Response(status=status.HTTP_204_NO_CONTENT)
