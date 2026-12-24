"""Every address the backend answers. An app keeps its own list; this file says where each one starts."""

from django.urls import URLPattern, URLResolver

urlpatterns: list[URLPattern | URLResolver] = []
