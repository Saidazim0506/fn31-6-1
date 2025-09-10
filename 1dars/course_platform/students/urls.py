from django.urls import path
from .views import student

app_name = "students"

urlpatterns = [
    path('', student, name="student"),
]