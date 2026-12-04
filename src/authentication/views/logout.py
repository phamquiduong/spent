from django.contrib import messages
from django.contrib.auth import logout
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.utils.translation import gettext_lazy as _


def logout_view(request: HttpRequest) -> HttpResponse:
    logout(request)
    messages.success(request, _("good bye"))
    return redirect("home")
