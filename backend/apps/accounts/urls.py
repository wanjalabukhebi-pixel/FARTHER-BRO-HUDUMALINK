from django.urls import path
from . import views
from . import registration_views

urlpatterns = [
    path("", views.accounts_home, name="accounts-home"),

    path(
        "register/",
        registration_views.register_user,
        name="register-user"
    ),
]
