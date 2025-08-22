from django.shortcuts import render, redirect
from .models import Note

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
    }
    return render(request,"app1/child.html",contex)
