from django.utils import translation


class UserLanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        language = request.user.language if request.user.is_authenticated else "vi"

        translation.activate(language)
        request.LANGUAGE_CODE = language

        try:
            return self.get_response(request)
        finally:
            translation.deactivate()
