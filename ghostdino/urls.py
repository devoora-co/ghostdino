from django.contrib import admin
from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path

from home import views as home_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home_views.root, name="root"),
    *i18n_patterns(path("", include("home.urls"))),
]
