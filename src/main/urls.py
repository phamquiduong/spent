from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("common.urls")),
    path("account/", include("account.urls")),
    path("auth/", include("authentication.urls")),
]
