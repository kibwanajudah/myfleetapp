from fleet.tenancy import TenantLoginView
from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path("accounts/login/", TenantLoginView.as_view(), name="login"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("procurement/", include("release3.urls")),
    path("workshop/", include("release4.urls")),
    path("", include("fleet.urls")),
]
