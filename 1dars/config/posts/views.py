from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
# Create your views here.

def post(request: HttpRequest):
    return HttpResponse("Post bolimi")