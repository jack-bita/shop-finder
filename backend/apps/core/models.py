"""What every table has: an id, and the dates it was created and changed. core has no table of its own."""

import uuid

from django.db import models


class BaseModel(models.Model):
    # Version 7 starts with the time, so new rows land at the end of the index, and an id in an address
    # doesn't tell how many rows there are.
    id = models.UUIDField(primary_key=True, default=uuid.uuid7, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    # Django fills this in on save(). A queryset's update() goes past it, and so does save(update_fields=[…])
    # that doesn't name it.
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
