from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext_lazy as _

from account.forms.change_password import ChangePasswordForm
from account.models import User
from authentication.decorators.auth import require_auth


@require_auth
def change_password_view(request: HttpRequest) -> HttpResponse:
    user = get_object_or_404(User, id=request.user.id)
    form = ChangePasswordForm(request.POST or None, user=user)

    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, _("password changed"))
        return redirect("account-personal-info")

    return render(request, "account/pages/change-password.html", {"form": form})
