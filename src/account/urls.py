from django.urls import path

from account.views.register import register_view
from account.views.update_profile import (
    change_password_view,
    update_email_view,
    update_full_name_view,
    update_language_view,
    update_phone_view,
    update_profile_view,
    update_telegram_view,
    update_username_view,
)
from account.views.verify_email import send_verify_email_view, verify_email_view

urlpatterns = [
    path("register", register_view, name="account-register"),
    # Profile
    path("profile", update_profile_view, name="account-update-profile"),
    path("profile/username", update_username_view, name="account-update-username"),
    path("profile/email", update_email_view, name="account-update-email"),
    path("profile/phone", update_phone_view, name="account-update-phone"),
    path("profile/password", change_password_view, name="account-update-password"),
    path("profile/full-name", update_full_name_view, name="account-update-full-name"),
    path("profile/language", update_language_view, name="account-update-language"),
    path("profile/telegram", update_telegram_view, name="account-update-telegram"),
    # Verify email
    path("send-verify-email", send_verify_email_view, name="account-send-verify-email"),
    path("verify-email", verify_email_view, name="account-verify-email"),
]
