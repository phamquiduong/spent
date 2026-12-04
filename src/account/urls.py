from django.urls import path

from account.views.personal_info import personal_info_view
from account.views.register import register_view

urlpatterns = [
    path("register", register_view, name="account-register"),
    path("personal-info", personal_info_view, name="account-personal-info"),
]
