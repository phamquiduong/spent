from http import HTTPMethod, HTTPStatus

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
    # Delete expired OTP
    OTP.objects.filter(user=request.user, expired_at__lt=timezone.now()).delete()

    otp, created = OTP.objects.get_or_create(user=request.user)
    if created:
        # Send verify email when generate new OTP
        request.user.send_verify_email(otp=otp)  # type:ignore
        messages.success(request, _("otp code sent"))
    else:
        messages.success(request, _("verify email sent"))

    return redirect("account-verify-email")


@require_auth
def verify_email_view(request: HttpRequest) -> HttpResponse:
    status = HTTPStatus.OK
    form = VerifyEmailForm(request.POST or None, user=request.user)  # type:ignore

    if request.method == HTTPMethod.POST:
        if form.is_valid():
            form.save()
            messages.success(request, _("email verified"))
            return redirect("account-update-profile")
        else:
            status = HTTPStatus.BAD_REQUEST

    return render(request, "account/pages/verify-email.html", {"form": form}, status=status)
