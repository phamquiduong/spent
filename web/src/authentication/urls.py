from django.urls import path

from authentication.views.google import google_callback_view, google_login_view
from authentication.views.login import login_view
from authentication.views.logout import logout_view

urlpatterns = [
    path("login", login_view, name="auth-login"),
    path("logout", logout_view, name="auth-logout"),
    # Google
    path("google", google_login_view, name="auth-google-login"),
    path("google/callback", google_callback_view, name="auth-google-callback"),
]
