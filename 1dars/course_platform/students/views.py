from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
# Create your views here.

def student(request: HttpRequest):
    return HttpResponse("Student bolimi")