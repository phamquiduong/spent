from django.contrib import messages
from django.http import HttpRequest
from django.shortcuts import redirect
from django.utils.translation import gettext_lazy as _


def require_auth(view_func):
    def wrapped_view(request: HttpRequest, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, _("login required"))
            return redirect("auth-login")
        return view_func(request, *args, **kwargs)

    return wrapped_view


def require_not_auth(view_func):
    def wrapped_view(request: HttpRequest, *args, **kwargs):
        if request.user.is_authenticated:
            messages.warning(request, _("already logged in"))
            return redirect("home")
        return view_func(request, *args, **kwargs)

    return wrapped_view
