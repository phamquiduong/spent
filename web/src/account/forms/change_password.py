from django import forms
from django.contrib.auth.password_validation import validate_password
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from account.models import User


class ChangePasswordForm(forms.Form):
    current_password = forms.CharField()
    password = forms.CharField()
    password2 = forms.CharField()

    def __init__(self, *args, user: User, **kwargs):
        super().__init__(*args, **kwargs)
        self._user = user

    def clean_current_password(self):
        current_password = self.cleaned_data["current_password"]

        # Check current password is correct
        if not self._user.check_password(current_password):
            raise forms.ValidationError(_("current password incorrect"))

        return current_password

    def clean_password(self):
        current_password = self.cleaned_data["current_password"]
        password = self.cleaned_data["password"]

        # Validate new password with settings.AUTH_PASSWORD_VALIDATORS
        validate_password(password, user=self._user)

        # Check new password is the same as current password
        if current_password == password:
            raise forms.ValidationError(_("password same as current"))

        return password

    def clean_password2(self):
        current_password = self.cleaned_data["current_password"]
        password = self.cleaned_data["password"]
        password2 = self.cleaned_data["password2"]

        # Check confirm password mismatch
        if current_password and password and password != password2:
            raise forms.ValidationError(_("password mismatch"))

        return password2

    def save(self) -> User:
        password = self.cleaned_data["password"]

        self._user.set_password(password)
        self._user.last_password_change = timezone.now()
        self._user.save(update_fields=["password", "last_password_change"])

        return self._user
