import logging
import smtplib

import httpx
from celery import shared_task
from django.conf import settings
from django.core.mail import EmailMultiAlternatives

from notification.models import CallAPIHistory, SendMailHistory, TaskStatus

_logger = logging.getLogger(__name__)


@shared_task
def call_post(task_id: str) -> None:
    history = CallAPIHistory.objects.get(id=task_id)

    history.status = TaskStatus.RUNNING
    history.save(update_fields=["status"])

    try:
        response = httpx.post(history.url, json=history.request)

        history.response_code = response.status_code
        history.response_body = response.json()
        history.save(update_fields=["response_code", "response_body"])

        response.raise_for_status()
        history.status = TaskStatus.SUCCESS
        history.save(update_fields=["status"])
    except httpx.HTTPError:
        _logger.exception("Call API error")
        history.status = TaskStatus.FAILED
        history.save(update_fields=["status"])


@shared_task
def send_mail(task_id: str) -> None:
    history = SendMailHistory.objects.get(id=task_id)

    history.status = TaskStatus.RUNNING
    history.save(update_fields=["status"])

    try:
        msg = EmailMultiAlternatives(
            subject=history.subject,
            body=history.html_content,
            from_email=settings.FROM_EMAIL,
            to=history.to,
        )
        msg.attach_alternative(history.html_content, "text/html")
        msg.send()

        history.status = TaskStatus.SUCCESS
        history.save(update_fields=["status"])
    except smtplib.SMTPException, OSError:
        _logger.exception("Send mail error")
        history.status = TaskStatus.FAILED
        history.save(update_fields=["status"])
