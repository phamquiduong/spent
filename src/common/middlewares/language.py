from django.utils import translation


class UserLanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = request.user

        if user.is_authenticated:
            translation.activate(user.language)
            request.LANGUAGE_CODE = user.language

        return self.get_response(request)
