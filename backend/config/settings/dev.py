"""Settings for a laptop. Never used on a server."""

from config.settings.base import *

DEBUG = True
# Not a secret: it protects nothing outside this laptop.
SECRET_KEY = "only-for-a-laptop"  # noqa: S105
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]
