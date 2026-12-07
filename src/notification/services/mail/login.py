from pydantic import BaseModel

from notification.services.base import BaseMailService


class LoginMailContext(BaseModel):
    username: str
    message: str


class LoginMailService(BaseMailService):
    _subject: str = "[no-reply] Test send mail feature"
    _template: str = "mail/login.html"

    def send(self, to: str | list[str], context: LoginMailContext):
        return super().send(to, context)
