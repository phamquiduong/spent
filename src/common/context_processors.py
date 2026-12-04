from django.conf import settings
from django.http import HttpRequest


def languages(request: HttpRequest):
    return {
        "LANGUAGES": settings.LANGUAGES,
    }
