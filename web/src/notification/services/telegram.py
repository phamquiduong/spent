import re
from typing import override

from notification.models import CallAPIHistory
from notification.services.base import BaseProvider
from notification.tasks import call_post


class TelegramProvider(BaseProvider):
    def __init__(self, bot_token: str, chat_id: str) -> None:
        self._telegram_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        self._chat_id = chat_id

    @staticmethod
    def _build_link(display: str, url: str) -> str:
        return f'<a href="{url}">{display}</a>'

    @staticmethod
    def build_message(template: str) -> str:
        return re.sub(
            r"\[([^\]]+)\]\(([^)]+)\)",
            lambda match: TelegramProvider._build_link(*match.groups()),
            template,
        )

    @override
    def send(self, message: str) -> None:
        request = {"chat_id": self._chat_id, "text": message, "parse_mode": "HTML"}
        history = CallAPIHistory.objects.create(url=self._telegram_url, request=request)
        call_post.delay(task_id=str(history.id))
