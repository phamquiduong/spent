from django.urls import path

from account.views.change_password import change_password_view
from account.views.register import register_view
from account.views.update_profile import update_profile_view
from account.views.verify_email import send_verify_email_view, verify_email_view

urlpatterns = [
    path("register", register_view, name="account-register"),
    # Profile
    path("profile", update_profile_view, name="account-update-profile"),
    path("change-password", change_password_view, name="account-change-password"),
    # Verify email
    path("send-verify-email", send_verify_email_view, name="account-send-verify-email"),
    path("verify-email", verify_email_view, name="account-verify-email"),
]
