from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _

phone_number_validator = RegexValidator(
    regex=r"^\+[1-9]\d{1,2}\d{4,12}$",
    message=_("invalid international phone"),
)


username_validator = RegexValidator(
    regex=r"^(?!g_[0-9]+$)[a-zA-Z0-9_]+$",
    message=_("invalid username format"),
)
