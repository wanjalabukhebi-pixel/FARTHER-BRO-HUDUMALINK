from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


def home(request):
    return JsonResponse({
        "system": "FARTHER BRO HudumaLink",
        "developer": "FARTHER BRO SOFTWARE DEVELOPER",
        "status": "Development in progress",
        "message": "Welcome to HudumaLink!"
    })


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
    path("api/accounts/", include("apps.accounts.urls")),
]

