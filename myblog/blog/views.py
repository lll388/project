from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request,'blog/home.html',{'site_name':'我的博客'})

# Create your views here.
