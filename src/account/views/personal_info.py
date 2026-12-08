from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import translation
from django.utils.translation import gettext_lazy as _

from account.forms.personal_info import PersonalInfoForm
from account.models import User
from authentication.decorators.auth import require_auth


@require_auth
def personal_info_view(request: HttpRequest) -> HttpResponse:
    user = get_object_or_404(User, id=request.user.id)
    form = PersonalInfoForm(request.POST or None, instance=user)

    if form.is_valid():
        user = form.save()
        translation.activate(user.language)
        messages.success(request, _("personal info updated"))
        return redirect("account-personal-info")

    context = {
        "form": form,
        "languages": User.Language,
    }
    return render(request, "account/pages/personal-info.html", context)
