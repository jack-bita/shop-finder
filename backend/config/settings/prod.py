"""Settings for the server. Everything secret or particular to it comes from environment variables."""

from config.env import required, required_list
from config.settings.base import *

SECRET_KEY = required("DJANGO_SECRET_KEY")
ALLOWED_HOSTS = required_list("DJANGO_ALLOWED_HOSTS")
