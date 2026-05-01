from rest_framework.views import exception_handler
from rest_framework.response import Response


def drf_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return None

    data = response.data

    if "detail" in data:
        message = str(data["detail"])
    else:
        # Erreurs de validation : {"field": ["msg", ...], ...}
        parts = []
        for field, errors in data.items():
            if isinstance(errors, list):
                parts.append(str(errors[0]))
            else:
                parts.append(str(errors))
        message = parts[0] if len(parts) == 1 else " | ".join(parts)

    response.data = {"message": message}
    return response
