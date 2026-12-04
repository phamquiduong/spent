from typing import ClassVar

from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as AbstractUserManager
from django.db import models
from django.utils.translation import gettext_lazy as _

from common.validators import phone_number_validator


class UserManager(AbstractUserManager):
    @classmethod
    def normalize_email(cls, email):
        return super().normalize_email(email) if email is not None else None


class User(AbstractUser):
    email = models.EmailField(_("email address"), unique=True, blank=True, null=True)
    phone_number = models.CharField(
        _("phone number"), max_length=16, unique=True, null=True, blank=True, validators=[phone_number_validator]
    )

    REQUIRED_FIELDS: ClassVar[list] = []

    objects = UserManager()

    class Meta:
        db_table = "users"
