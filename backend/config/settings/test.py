"""Settings for pytest: close to production, with nothing to set up first."""

from config.settings.base import *

# Not a secret: it signs nothing that leaves a test.
SECRET_KEY = "only-for-tests"  # noqa: S105
# The host name Django's test client uses.
ALLOWED_HOSTS = ["testserver"]
