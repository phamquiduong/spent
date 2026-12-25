from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.utils.translation import gettext_lazy as _

from common.models import TimestampMixin, UUIDPrimaryMixin


class TaskStatus(models.TextChoices):
    PENDING = "pending", _("pending")
    RUNNING = "running", _("running")
    SUCCESS = "success", _("success")
    FAILED = "failed", _("failed")


class CallAPIHistory(UUIDPrimaryMixin, TimestampMixin):
    url = models.CharField(_("url"), max_length=1024)

    request = models.JSONField(_("request"))

    response_code = models.PositiveSmallIntegerField(_("response code"), null=True)
    response_body = models.JSONField(_("response body"), null=True)

    status = models.CharField(
        _("status"),
        max_length=7,
        choices=TaskStatus,
        default=TaskStatus.PENDING,
    )

    class Meta:
        db_table = "call_api_histories"
        verbose_name = _("api call history")
        verbose_name_plural = _("api call histories")
        managed = False


class SendMailHistory(UUIDPrimaryMixin, TimestampMixin):
    to = ArrayField(models.EmailField(), verbose_name=_("recipients"))

    subject = models.CharField(_("subject"), max_length=255)
    html_content = models.TextField(_("html content"))

    status = models.CharField(
        _("status"),
        max_length=7,
        choices=TaskStatus,
        default=TaskStatus.PENDING,
    )

    class Meta:
        db_table = "send_mail_histories"
        verbose_name = _("email sending history")
        verbose_name_plural = _("email sending histories")
        managed = False
