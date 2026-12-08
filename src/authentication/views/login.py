from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from authentication.decorators.auth import require_not_auth
from authentication.forms.login import LoginForm


@require_not_auth
def login_view(request: HttpRequest) -> HttpResponse:
    form = LoginForm(request.POST or None)

    if form.is_valid() and form.user:
        user = form.user

        login(request, user)

        user.send_login_email()
        user.send_login_notification()

        messages.success(request, _("login success"))
        return redirect("home")

    return render(request, "auth/pages/login.html", {"form": form})
