from abc import ABC, abstractmethod

from django.template.loader import render_to_string
from pydantic import BaseModel

from notification.models import SendMailHistory
from notification.tasks import send_mail


class BaseProvider(ABC):
    @staticmethod
    @abstractmethod
    def build_message(template: str) -> str: ...

    @abstractmethod
    def send(self, message: str) -> None: ...


class Notification:
    def __init__(self, *providers: BaseProvider) -> None:
        self._providers = providers

    def send(self, message: str) -> None:
        for provider in self._providers:
            message = provider.build_message(message)
            if message:
                provider.send(message)


class BaseMailService(ABC):
    _subject: str
    _template: str

    def send(self, to: str | list[str], context: BaseModel | None = None):
        to = to if isinstance(to, list) else [to]
        context_dict = context.model_dump() if context else {}

        html_content = render_to_string(self._template, context_dict)

        history = SendMailHistory.objects.create(subject=self._subject, html_content=html_content, to=to)

        send_mail.delay(task_id=str(history.id))
