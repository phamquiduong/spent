import secrets
from datetime import datetime

from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


def random_otp() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


def get_expired_at() -> datetime:
    return timezone.now() + settings.OTP_EXPIRED


class OTP(models.Model):
    user = models.OneToOneField(
        "account.User",
        on_delete=models.CASCADE,
        verbose_name=_("user"),
    )
    code = models.CharField(_("otp code"), max_length=6, default=random_otp)
    expired_at = models.DateTimeField(_("expiration time"), default=get_expired_at)

    class Meta:
        db_table = "otp_code"
        verbose_name = _("otp")
        verbose_name_plural = _("otps")
