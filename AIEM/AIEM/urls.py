from django.contrib import admin
from django.urls import path, include
from accounts.views import login_view   

urlpatterns = [
    path('admin/', admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", login_view, name="root_login"),
    path("", include("invoices.urls")),
    path("expenses/", include("expenses.urls")),
    path("reports/", include("reports.urls")),
]
