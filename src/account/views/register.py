from http import HTTPMethod, HTTPStatus

from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from account.forms.register import RegisterForm
from authentication.decorators.auth import require_not_auth


@require_not_auth
def register_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.CREATED
    form = RegisterForm(request.POST or None)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            user = form.save()
            if user:
                login(request, user)

                messages.success(request, _("account created"))
                return redirect("home")
            else:
                # Handle username unique constraint
                status = HTTPStatus.BAD_REQUEST
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/register.html", {"form": form}, status=status)
