from django.db import models

from common.models import TimestampMixin, UUIDPrimaryMixin


class TaskStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    RUNNING = "RUNNING", "Running"
    SUCCESS = "SUCCESS", "Success"
    FAILED = "FAILED", "Failed"


class CallAPIHistory(UUIDPrimaryMixin, TimestampMixin):
    url = models.CharField(max_length=1024)

    request = models.JSONField()

    response_code = models.PositiveSmallIntegerField(null=True)
    response_body = models.JSONField(null=True)

    status = models.CharField(max_length=7, choices=TaskStatus, default=TaskStatus.PENDING)

    class Meta:
        db_table = "call_api_histories"


class SendMailHistory(UUIDPrimaryMixin, TimestampMixin):
    subject = models.CharField(max_length=255)
    html_content = models.TextField()
    to = models.JSONField()

    status = models.CharField(max_length=7, choices=TaskStatus, default=TaskStatus.PENDING)

    class Meta:
        db_table = "send_mail_histories"
