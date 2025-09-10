from django.urls import path
from .views import post

app_name = "posts"

urlpatterns=[
    path('', post, name="posts"),
]