from django.core.validators import RegexValidator

phone_number_validator = RegexValidator(
    regex=r"^\+[1-9]\d{1,2}\d{4,12}$",
    message="Enter a valid international phone number (e.g. +84123456789).",
)
