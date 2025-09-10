from django.urls import path
from .views import payment

app_name = "payments"

urlpatterns = [
    path('', payment, name="payment"),
]