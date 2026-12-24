"""What every API route gets when it says nothing itself."""

from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory
from rest_framework.views import APIView


class ForgetfulView(APIView):
    """A route whose author forgot to say who may use it."""

    def get(self, request: Request) -> Response:
        return Response({"draft_shop": "should not be seen"})


def test_a_route_that_does_not_say_who_may_use_it_is_closed() -> None:
    response = ForgetfulView.as_view()(APIRequestFactory().get("/"))
    assert response.status_code == 403
    assert "draft_shop" not in response.data
