""" 
this is main logic file where all the login of the 
Django application will be written 
like views, models etc
"""

from django.http import HttpResponse
from django.shortcuts import render

def home (request):
    return render(request, 'website/index.html')
def about (request):
    return render(request, 'website/about.html')
def contact (request):
    return render(request, 'website/contact.html')