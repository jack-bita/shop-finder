"""Every address the backend answers. An app keeps its own list; this file says where each one starts."""

import os

from django.urls import include, path

urlpatterns = [
    path("api/v1/", include("apps.core.api.urls")),
]
