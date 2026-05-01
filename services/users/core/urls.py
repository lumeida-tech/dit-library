import base64
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView

_EXPECTED = base64.b64encode(b"dit-library:libraryM2@2026").decode()


def _docs_auth(view_func):
    def wrapper(request, *args, **kwargs):
        auth = request.META.get("HTTP_AUTHORIZATION", "")
        if auth.startswith("Basic ") and auth[6:] == _EXPECTED:
            return view_func(request, *args, **kwargs)
        response = HttpResponse("Unauthorized", status=401)
        response["WWW-Authenticate"] = 'Basic realm="DIT Library Docs"'
        return response
    return wrapper


urlpatterns = [
    path("admin/",  admin.site.urls),
    path("api/",    include("features.users.urls")),
    path("schema/", _docs_auth(SpectacularAPIView.as_view()),                         name="schema"),
    path("docs/",   _docs_auth(SpectacularRedocView.as_view(url_name="schema")),      name="redoc"),
    path("health/", lambda r: __import__("django.http", fromlist=["JsonResponse"]).JsonResponse({"status": "ok"})),
]
