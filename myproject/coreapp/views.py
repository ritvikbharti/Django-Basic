from django.shortcuts import render, redirect
from .models import Note
from .models import Announcement


def notes_list(request):
    notes = Note.objects.all().order_by('-created_at')
    return render(request, 'notes_list.html', {'notes': notes})

def add_note(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        Note.objects.create(title=title, content=content)
        return redirect('notes_list')
    return render(request, 'add_note.html')

def index(request):
    contex = {
        "username": "Ritvik",
        "password" : "aslkjxlakjx",
        "mylist" : [1,2,3,4,5],
        "otp" : "hellp",
       "students" : ["Ritvik","Tamanna","Aditya","Sourav","Sahil"]
    }
    return render(request,"app1/child.html",contex)
ANNOUNCEMENTS = {
    1: [" Exam Scheduled Released Yesterday"],
    2: [" Holiday notice", "Day 2: Assignment submission"],
    3: [" Guest lecture "],
}

def recent_day(request, day_id):
    announcements = ANNOUNCEMENTS.get(day_id, ["No announcements for this day"])
    return render(request, "app1/recent_day.html", {
        "day_id": day_id,
        "announcements": announcements,
        "isurgent": bool,
    })

def home(request):
    contex = {
      "welcome" : "Welcome to campus Portal"
    }
    return render(request,"app1/home.html",contex)