from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from account.forms.register import RegisterForm
from authentication.decorators.auth import require_not_auth


@require_not_auth
def register_view(request: HttpRequest) -> HttpResponse:
    form = RegisterForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        if user:
            messages.success(request, _("create account success"))
            login(request, user)
            return redirect("home")

    return render(request, "account/pages/register.html", {"form": form})
