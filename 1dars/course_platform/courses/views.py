from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

# Create your views here.

def course(request: HttpRequest):
    return HttpResponse("Course bolimi")