

# Create your views here.
from django.shortcuts import render, redirect
from .models import Task

def home(request):
    if request.method == 'POST':

        print(request.POST)   # Debugging

        title = request.POST.get('title')

        if title and title.strip():
            Task.objects.create(title=title)

        return redirect('home')

    tasks = Task.objects.all()

    return render(request, 'home.html', {'tasks': tasks})

def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('home')

def complete_task(request, id):
    task = Task.objects.get(id=id)
    task.completed = True
    task.save()
    return redirect('home')

def edit_task(request, id):
    task = Task.objects.get(id=id)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.save()
        return redirect('home')

    return render(request, 'edit.html', {'task': task})