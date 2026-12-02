from typing import ClassVar

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

from common.validators import phone_number_validator


class User(AbstractUser):
    email = models.EmailField(_("email address"), unique=True, blank=True, null=True)
    phone_number = models.CharField(
        _("phone number"), max_length=16, unique=True, null=True, blank=True, validators=[phone_number_validator]
    )

    REQUIRED_FIELDS: ClassVar[list] = []

    class Meta:
        db_table = "users"
