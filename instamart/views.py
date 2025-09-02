from django.shortcuts import render
from django.http import HttpResponse
def milk(request):
     return HttpResponse('milk is ready to hav')
def sprouts(request):
    return HttpResponse('sprouts is ready to have')

# Create your views here.
