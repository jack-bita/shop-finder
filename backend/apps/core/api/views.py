"""The health check: Compose and the deploy ask it whether the backend works."""

from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.core.health import PARTS, parts_that_are_down


class HealthView(APIView):
    # Public: the machines that ask have no account. The answer names a part and nothing more.
    permission_classes = [AllowAny]

    def get(self, request: Request) -> Response:
        down = parts_that_are_down()
        return Response(
            {"status": "down" if down else "ok", **{part: "down" if part in down else "ok" for part in PARTS}},
            # 503: a machine reads the number, not the words. The deploy goes back when it isn't 200.
            status=503 if down else 200,
        )
