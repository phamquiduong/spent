from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _

phone_number_validator = RegexValidator(
    regex=r"^\+[1-9]\d{1,2}\d{4,12}$",
    message=_("enter a valid international phone number (e.g. +84123456789)."),
)


username_validator = RegexValidator(
    regex=r"^[a-zA-Z0-9_]+$",
    message=_("usernames may only contain letters, numbers, and underscores"),
)
