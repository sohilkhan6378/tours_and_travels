"""Response and error helper utilities."""
from typing import Any

from rest_framework.response import Response


def api_response(message: str, data: Any = None, status_ok: bool = True, status_code: int = 200) -> Response:
    return Response({'status': status_ok, 'message': message, 'data': data}, status=status_code)
