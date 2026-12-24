import uuid

from django.db import models


class UUIDPrimaryMixin(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid7)

    class Meta:
        abstract = True


class TimestampMixin(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
