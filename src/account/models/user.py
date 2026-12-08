from typing import Any, ClassVar

from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as AbstractUserManager
from django.db import models
from django.utils.translation import gettext_lazy as _

from account.models.otp import OTP
from common.validators import phone_number_validator
from notification.services.base import Notification
from notification.services.mail.login import LoginMailContext, LoginMailService
from notification.services.mail.verify_email import VerifyEmailMailContext, VerifyEmailMailService
from notification.services.telegram import TelegramProvider


class Language(models.TextChoices):
    VI = "vi", "Tiếng Việt"
    EN = "en", "English"
    JA = "ja", "日本語"


class UserManager(AbstractUserManager):
    @classmethod
    def normalize_email(cls, email):
        return super().normalize_email(email) if email is not None else None


class User(AbstractUser):
    # Password
    last_password_change = models.DateTimeField(_("last password change"), auto_now_add=True)

    # Email
    email = models.EmailField(_("email address"), unique=True, blank=True, null=True)
    email_verified = models.BooleanField(_("email verified"), default=False)

    # Phone number
    phone_number = models.CharField(
        _("phone number"),
        max_length=16,
        unique=True,
        null=True,
        blank=True,
        validators=[phone_number_validator],
    )

    # Profile
    first_name = models.CharField(_("first name"), max_length=150, blank=True, null=True)
    last_name = models.CharField(_("last name"), max_length=150, blank=True, null=True)
    middle_name = models.CharField(_("middle name"), max_length=150, blank=True, null=True)

    @property
    def full_name(self):
        return " ".join(
            name.strip() for name in [self.last_name, self.middle_name, self.first_name] if name and name.strip()
        )

    # I18n
    language = models.CharField(_("language"), max_length=2, choices=Language, default=Language.VI)

    # Telegram
    telegram_bot_token = models.CharField(_("telegram bot token"), max_length=255, blank=True, null=True)
    telegram_chat_id = models.CharField(_("telegram chat id"), max_length=255, blank=True, null=True)

    REQUIRED_FIELDS: ClassVar[list] = []

    objects = UserManager()

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

        # Init notification
        providers = []
        if self.telegram_bot_token and self.telegram_chat_id:
            providers.append(TelegramProvider(bot_token=self.telegram_bot_token, chat_id=self.telegram_chat_id))
        self._notification = Notification(*providers)

    def save(self, *args, **kwargs):
        if self.pk:
            old_email = type(self).objects.filter(pk=self.pk).values_list("email", flat=True).first()

            # Set email not verified and clean OTP when update new email
            if old_email != self.email:
                self.email_verified = False
                OTP.objects.filter(user=self).delete()

        super().save(*args, **kwargs)

    def send_login_email(self):
        if self.email and self.email_verified:
            LoginMailService().send(to=self.email, context=LoginMailContext(username=self.username))

    def send_login_notification(self):
        msg = _("suspicious login alert")
        self._notification.send(str(msg))

    def send_verify_email(self, otp: OTP):
        if self.email and not self.email_verified:
            VerifyEmailMailService().send(
                to=self.email,
                context=VerifyEmailMailContext(username=self.username, otp_code=otp.code, expired_at=otp.expired_at),
            )

    class Meta:
        db_table = "users"
        verbose_name = _("user")
        verbose_name_plural = _("users")
