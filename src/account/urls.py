from django.urls import path

from account.views.register import register_view

urlpatterns = [
    path("register", register_view, name="account-register"),
]
