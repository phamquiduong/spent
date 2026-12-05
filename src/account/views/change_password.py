from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from account.forms.change_password import ChangePasswordForm
from authentication.decorators.auth import require_auth


@require_auth
def change_password_view(request: HttpRequest) -> HttpResponse:
    form = ChangePasswordForm(request.POST or None, user=request.user)  # type:ignore

    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, _("change password success"))
        return redirect("account-personal-info")

    return render(request, "account/pages/change-password.html", {"form": form})
