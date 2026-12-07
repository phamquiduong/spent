from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from authentication.decorators.auth import require_not_auth
from authentication.forms.login import LoginForm
from notification.services.mail.login import LoginMailContext, LoginMailService


@require_not_auth
def login_view(request: HttpRequest) -> HttpResponse:
    form = LoginForm(request.POST or None)

    if form.is_valid() and form.user:
        user = form.user
        login(request, user)

        messages.success(request, _("login success"))

        msg = _("suspicious login alert")
        msg = str(msg)

        if user.email and user.email_verified:
            LoginMailService().send(to=user.email, context=LoginMailContext(username=user.username, message=msg))

        user.notification.send(msg)

        return redirect("home")

    return render(request, "auth/pages/login.html", {"form": form})
