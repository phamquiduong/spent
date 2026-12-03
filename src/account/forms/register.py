from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.db import IntegrityError
from django.utils.translation import gettext_lazy as _

from common.validators import username_validator

User = get_user_model()


class RegisterForm(forms.Form):
    username = forms.CharField(validators=[username_validator])
    password = forms.CharField(validators=[validate_password])
    password2 = forms.CharField()

    def clean_username(self):
        return self.cleaned_data["username"].lower()

    def clean_password2(self):
        password = self.cleaned_data.get("password")
        password2 = self.cleaned_data.get("password2")

        if password and password != password2:
            raise forms.ValidationError(_("passwords do not match."))

        return password2

    def save(self):
        try:
            return User.objects.create_user(
                username=self.cleaned_data["username"],
                password=self.cleaned_data["password"],
            )
        except IntegrityError:
            self.add_error("username", _("this username is already taken, please choose another one."))
