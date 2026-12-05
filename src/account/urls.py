from django.urls import path

from account.views.change_password import change_password_view
from account.views.personal_info import personal_info_view
from account.views.register import register_view

urlpatterns = [
    path("register", register_view, name="account-register"),
    path("personal-info", personal_info_view, name="account-personal-info"),
    path("change-password", change_password_view, name="account-change-password"),
]
