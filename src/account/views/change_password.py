from http import HTTPMethod, HTTPStatus

from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from account.forms.change_password import ChangePasswordForm
from authentication.decorators.auth import require_auth


@require_auth
def change_password_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK
    form = ChangePasswordForm(request.POST or None, user=request.user)  # type:ignore

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            user = form.save()

            # Re-login current session
            login(request, user)

            messages.success(request, _("password changed"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/change-password.html", {"form": form}, status=status)
