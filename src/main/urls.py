from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path

urlpatterns = [
    # Favicon
    path("favicon.ico", lambda request: redirect("/static/favicon/favicon.ico", permanent=True)),
    # Admin page
    path("admin/", admin.site.urls),
    # My pages
    path("", include("common.urls")),
    path("account/", include("account.urls")),
    path("auth/", include("authentication.urls")),
]
