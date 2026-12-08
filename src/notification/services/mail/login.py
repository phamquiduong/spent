from django.utils.translation import gettext_lazy as _
from pydantic import BaseModel

from notification.services.base import BaseMailService


class LoginMailContext(BaseModel):
    username: str


class LoginMailService(BaseMailService):
    _subject: str = str(_("new login detected"))
    _template: str = "mail/login.html"

    def send(self, to: str | list[str], context: LoginMailContext):
        return super().send(to, context)
