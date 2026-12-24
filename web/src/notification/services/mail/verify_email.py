from datetime import datetime

from django.utils.translation import gettext_lazy as _
from pydantic import BaseModel

from notification.services.base import BaseMailService


class VerifyEmailMailContext(BaseModel):
    username: str
    otp_code: str
    expired_at: datetime


class VerifyEmailMailService(BaseMailService):
    _subject: str = str(_("verify your email address"))
    _template: str = "mail/verify-email.html"

    def send(self, to: str | list[str], context: VerifyEmailMailContext):
        return super().send(to, context)
