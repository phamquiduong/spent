from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.views.decorators.http import require_POST

from account.forms.verify_email import VerifyEmailForm
from account.models import OTP
from authentication.decorators.auth import require_auth


@require_POST
@require_auth
def send_verify_email_view(request: HttpRequest) -> HttpResponse:
    OTP.objects.filter(user=request.user, expired_at__lt=timezone.now()).delete()

    otp, created = OTP.objects.get_or_create(user=request.user)
    if created:
        request.user.send_verify_email(otp=otp)
        messages.success(request, _("otp code sent"))
    else:
        messages.success(request, _("verify email sent"))

    return redirect("account-verify-email")


def verify_email_view(request: HttpRequest) -> HttpResponse:
    form = VerifyEmailForm(request.POST or None, user=request.user)

    if form.is_valid():
        form.save()
        messages.success(request, _("email verified"))
        return redirect("account-personal-info")

    return render(request, "account/pages/verify-email.html", {"form": form})
