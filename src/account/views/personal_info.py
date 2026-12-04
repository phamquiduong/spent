from django.contrib import messages
from django.contrib.auth import get_user_model
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from account.forms.personal_info import PersonalInfoForm
from authentication.decorators.auth import require_auth

User = get_user_model()


@require_auth
def personal_info_view(request: HttpRequest) -> HttpResponse:
    form = PersonalInfoForm(request.POST or None, instance=request.user)

    if form.is_valid():
        form.save()
        messages.success(request, _("update personal info success"))
        return redirect("account-personal-info")

    context = {
        "form": form,
        "languages": User.Language,  # type:ignore
    }
    return render(request, "account/pages/personal-info.html", context)
