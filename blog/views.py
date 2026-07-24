from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Note
from .forms import NoteForm
from django.shortcuts import get_object_or_404

def home(request):
    notes = Note.objects.all().order_by("-created")
    return render(request, "home.html", {"notes": notes})


@login_required
def create_note(request):

    if request.method == "POST":
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)
            note.author = request.user
            note.save()

            return redirect("home")

    else:
        form = NoteForm()

    return render(request, "note_form.html", {"form": form})