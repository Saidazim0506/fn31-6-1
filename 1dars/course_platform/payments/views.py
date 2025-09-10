from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
# Create your views here.

def payment(request: HttpRequest):
    return HttpResponse("Payment bolimi")