from django.shortcuts import render, redirect
from .models import Note
from .models import Announcement




def home(request):
    contex = {
      "welcome" : "Welcome to campus Portal"
    }
    return render(request,"app1/home.html",contex)


comments = [
    {"id": 1, "text": "This is the first comment"},
    {"id": 2, "text": "Great explanation, thanks!"},
    {"id": 3, "text": "Can you share more resources?"}
]

def addcomment(request):
    context = {"comments": comments}
    return render(request, "app1/addcomment.html", context)

def deletecomment(request):
    context = {"comments": comments}
    return render(request, "app1/deletecomment.html", context)

def editcomment(request):
    context = {"comments": comments}
    return render(request, "app1/editcomment.html", context)


 