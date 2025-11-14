from django.urls import path
from . import views

app_name = "compilers"

urlpatterns = [
    path("", views.index, name="index"),
    path("run/", views.run_code, name="run_code"),
    
    # Django compiler
    path("django/", views.index_django, name="index_django"),
    path("django/run/", views.run_code_django, name="run_code_django"),
]