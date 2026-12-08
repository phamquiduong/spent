from typing import ClassVar

from django import forms

from account.models import User


class UpdateProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields: ClassVar[list[str]] = [
            "username",
            "email",
            "phone_number",
            "first_name",
            "last_name",
            "middle_name",
            "language",
            "telegram_bot_token",
            "telegram_chat_id",
        ]
