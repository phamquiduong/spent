from http import HTTPMethod, HTTPStatus

from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import translation
from django.utils.translation import gettext_lazy as _

from account.forms.change_password import ChangePasswordForm
from account.forms.update_profile import (
    UpdateEmailForm,
    UpdateFullNameForm,
    UpdateLanguageForm,
    UpdatePhoneForm,
    UpdateTelegramForm,
    UpdateUsernameForm,
)
from account.models import User
from account.models.user import Language
from authentication.decorators.auth import require_auth


@require_auth
def update_profile_view(request: HttpRequest) -> HttpResponse:
    return render(request, "account/pages/update-profile/index.html")


@require_auth
def update_username_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK

    user = get_object_or_404(User, id=request.user.id)  # type:ignore
    form = UpdateUsernameForm(request.POST or None, instance=user)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            form.save()
            messages.success(request, _("profile updated"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/update-profile/username.html", {"form": form}, status=status)


@require_auth
def update_email_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK

    user = get_object_or_404(User, id=request.user.id)  # type:ignore
    form = UpdateEmailForm(request.POST or None, instance=user)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            form.save()
            messages.success(request, _("profile updated"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/update-profile/email.html", {"form": form}, status=status)


@require_auth
def update_phone_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK

    user = get_object_or_404(User, id=request.user.id)  # type:ignore
    form = UpdatePhoneForm(request.POST or None, instance=user)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            form.save()
            messages.success(request, _("profile updated"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/update-profile/phone.html", {"form": form}, status=status)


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

    return render(request, "account/pages/update-profile/password.html", {"form": form}, status=status)


@require_auth
def update_full_name_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK

    user = get_object_or_404(User, id=request.user.id)  # type:ignore
    form = UpdateFullNameForm(request.POST or None, instance=user)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            form.save()
            messages.success(request, _("profile updated"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/update-profile/full-name.html", {"form": form}, status=status)


@require_auth
def update_language_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK

    user = get_object_or_404(User, id=request.user.id)  # type:ignore
    form = UpdateLanguageForm(request.POST or None, instance=user)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            user = form.save()
            translation.activate(user.language)
            messages.success(request, _("profile updated"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(
        request, "account/pages/update-profile/language.html", {"form": form, "languages": Language}, status=status
    )


@require_auth
def update_telegram_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK

    user = get_object_or_404(User, id=request.user.id)  # type:ignore
    form = UpdateTelegramForm(request.POST or None, instance=user)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            form.save()
            messages.success(request, _("profile updated"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/update-profile/telegram.html", {"form": form}, status=status)
