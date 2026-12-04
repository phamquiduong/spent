from django.urls import path

from authentication.views.login import login_view
from authentication.views.logout import logout_view

urlpatterns = [
    path("login", login_view, name="auth-login"),
    path("logout", logout_view, name="auth-logout"),
]
