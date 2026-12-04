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

    first_name = models.CharField(_("first name"), max_length=150, blank=True, null=True)
    last_name = models.CharField(_("last name"), max_length=150, blank=True, null=True)
    middle_name = models.CharField(_("middle name"), max_length=150, blank=True, null=True)

    @property
    def full_name(self):
        return " ".join(
            name.strip() for name in [self.last_name, self.middle_name, self.first_name] if name and name.strip()
        )

    class Language(models.TextChoices):
        VI = "vi", "Tiếng Việt"
        EN = "en", "English"
        JA = "ja", "日本語"

    language = models.CharField(max_length=2, choices=Language, default=Language.VI)

    REQUIRED_FIELDS: ClassVar[list] = []

    objects = UserManager()

    class Meta:
        db_table = "users"
