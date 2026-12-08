from django import forms
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from account.models import OTP, User


class VerifyEmailForm(forms.Form):
    code = forms.CharField(max_length=6, min_length=6)

    def __init__(self, *args, user: User, **kwargs):
        super().__init__(*args, **kwargs)
        self._user = user

    def clean_otp(self):
        code = self.cleaned_data["code"]

        # Get valid otp of user
        otp = OTP.objects.filter(user=self._user, expired_at__gte=timezone.now()).first()

        # Check exist otp and code
        if not otp or otp.code != code:
            raise forms.ValidationError(_("otp code incorrect"))

        return otp

    def save(self):
        self._user.email_verified = True
        self._user.save(update_fields=["email_verified"])

        # Clean used OTP
        OTP.objects.filter(user=self._user).delete()
