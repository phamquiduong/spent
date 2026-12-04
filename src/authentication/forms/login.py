from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.utils.translation import gettext_lazy as _

from common.validators import username_validator

User = get_user_model()


class LoginForm(forms.Form):
    username = forms.CharField(validators=[username_validator])
    password = forms.CharField(validators=[validate_password])

    user: User | None = None

    def clean_username(self):
        username = self.cleaned_data["username"]
        self.user = User.objects.filter(username=username).first()

        if not self.user:
            raise forms.ValidationError(_("username does not exist"))

        return username

    def clean_password(self):
        password = self.cleaned_data["password"]

        if self.user and not self.user.check_password(password):
            raise forms.ValidationError(_("password is incorrect"))

        return password
