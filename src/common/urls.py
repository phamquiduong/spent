from django.urls import include, path

from common.views.home import home_view

urlpatterns = [
    path("", home_view, name="home"),
    path("i18n/", include("django.conf.urls.i18n")),
]
