from django import forms

from account.models import User


class UpdateUsernameForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("username",)


class UpdateEmailForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("email",)


class UpdatePhoneForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("phone_number",)


class UpdateFullNameForm(forms.ModelForm):
    class Meta:
        model = User
        fields = "first_name", "last_name", "middle_name"


class UpdateLanguageForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("language",)


class UpdateTelegramForm(forms.ModelForm):
    class Meta:
        model = User
        fields = "telegram_bot_token", "telegram_chat_id"
