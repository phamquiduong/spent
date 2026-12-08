import secrets
from datetime import datetime

from django.conf import settings
from django.db import models
from django.utils import timezone


def random_otp() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


def get_expired_at() -> datetime:
    return timezone.now() + settings.OTP_EXPIRED


class OTP(models.Model):
    user = models.OneToOneField("account.User", on_delete=models.CASCADE)
    code = models.CharField(max_length=6, default=random_otp)
    expired_at = models.DateTimeField(default=get_expired_at)

    class Meta:
        db_table = "otp_code"
