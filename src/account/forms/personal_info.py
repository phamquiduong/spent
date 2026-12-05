from typing import ClassVar

from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()


class PersonalInfoForm(forms.ModelForm):
    class Meta:
        model = User
        fields: ClassVar[list[str]] = [
            "username",
            "first_name",
            "last_name",
            "middle_name",
            "language",
            "telegram_bot_token",
            "telegram_chat_id",
        ]
