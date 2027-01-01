from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import LoginForm

app_name = "home"

urlpatterns = [
    path("", views.home, name="home"),
    path("prompt/", views.prompt, name="prompt"),
    path("about/", views.about, name="about"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="home/login.html",
            authentication_form=LoginForm,
            redirect_authenticated_user=True,
        ),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("panel/", views.panel, name="panel"),
    path("contact/", views.contact, name="contact"),
]
