import logging
from typing import Any

import httpx
from celery import shared_task
from django.conf import settings
from django.core.mail import EmailMultiAlternatives

_logger = logging.getLogger(__name__)


@shared_task
def call_post(url: str, json: dict[str, Any]) -> None:
    try:
        response = httpx.post(url, json=json)
        response.raise_for_status()
    except httpx.HTTPError:
        _logger.exception("Call API error")


@shared_task
def send_mail(subject: str, html_content: str, to: list[str]):
    msg = EmailMultiAlternatives(
        subject=subject,
        body=html_content,
        from_email=settings.FROM_EMAIL,
        to=to,
    )
    msg.attach_alternative(html_content, "text/html")
    msg.send()
