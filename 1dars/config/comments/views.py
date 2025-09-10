from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
# Create your views here.

def comment(request: HttpRequest):
    return HttpResponse("Comment bolimi")