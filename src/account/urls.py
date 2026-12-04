from django.urls import path

from account.views.logout import logout_view
from account.views.register import register_view

urlpatterns = [
    path("register", register_view, name="account-register"),
    path("logout", logout_view, name="account-logout"),
]
