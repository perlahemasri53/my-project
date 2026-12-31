from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def hello(request):
    return HttpResponse("Hello World !")


def index(request):
    return render(request,'home/index.html')


def about(request):
    return HttpResponse(
        "<h1>About Us Page</h1>"
        "<a href='../home/'>Back to Home</a>"
    )
def contact(request):
    return HttpResponse(
        "<h1>Contact Us Page</h1>"
        "<a href='../home/'>Back to Home</a>"
    )
