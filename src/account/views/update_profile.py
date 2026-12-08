from http import HTTPMethod, HTTPStatus

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import translation
from django.utils.translation import gettext_lazy as _

from account.forms.update_profile import UpdateProfileForm
from account.models import User
from account.models.user import Language
from authentication.decorators.auth import require_auth


@require_auth
def update_profile_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK

    user = get_object_or_404(User, id=request.user.id)  # type:ignore
    form = UpdateProfileForm(request.POST or None, instance=user)

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            user = form.save()
            translation.activate(user.language)
            messages.success(request, _("profile updated"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/update-profile.html", {"form": form, "languages": Language}, status=status)
