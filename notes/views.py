from django.shortcuts import render, redirect
from .models import Note

def home(request):
    if request.method == "POST":
        title = request.POST["title"]
        content = request.POST["content"]
        Note.objects.create(title=title, content=content)
        return redirect("/")

    notes = Note.objects.all()
    return render(request, "index.html", {"notes": notes})
