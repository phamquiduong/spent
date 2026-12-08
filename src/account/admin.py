from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _

from account.models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "email_verified",
        "phone_number",
        "language",
        "is_staff",
        "is_active",
    )
    list_filter = (
        "email_verified",
        "language",
        "is_staff",
        "is_active",
    )
    search_fields = ("username", "email", "phone_number", "first_name", "last_name", "middle_name")
    ordering = ("username",)
    readonly_fields = ("last_login", "date_joined", "last_password_change")

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (
            _("profile"),
            {
                "fields": (
                    "first_name",
                    "middle_name",
                    "last_name",
                    "email",
                    "email_verified",
                    "phone_number",
                ),
            },
        ),
        (
            _("preferences"),
            {"fields": ("language",)},
        ),
        (
            _("telegram"),
            {"fields": ("telegram_bot_token", "telegram_chat_id")},
        ),
        (
            _("account status"),
            {"fields": ("is_active", "is_staff")},
        ),
        (
            _("important dates"),
            {"fields": ("last_password_change", "last_login", "date_joined")},
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "password1",
                    "password2",
                    "email",
                    "phone_number",
                    "language",
                ),
            },
        ),
    )
