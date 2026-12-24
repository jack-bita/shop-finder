"""Settings for pytest: close to production, with nothing to set up first."""

from config.settings.base import *

SECRET_KEY = "only-for-tests"
# The host name Django's test client uses.
ALLOWED_HOSTS = ["testserver"]
