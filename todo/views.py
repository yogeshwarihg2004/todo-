from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Task

def dashboard(request):
    return render(request, 'dashboard.html')


# -----------------------------
# Register new users
# -----------------------------
def register(request):
    form = UserCreationForm()
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')
    return render(request, 'register.html', {'form': form})

# -----------------------------
# Task list page (home page)
# -----------------------------
@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)

    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            Task.objects.create(user=request.user, title=title)
        return redirect('task_list')

    return render(request, 'task_list.html', {'tasks': tasks})

# -----------------------------
# Mark task as completed
# -----------------------------
@login_required
def complete_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
        task.completed = True
        task.save()
    except Task.DoesNotExist:
        pass
    return redirect('task_list')

# -----------------------------
# Delete a task
# -----------------------------
@login_required
def delete_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
        task.delete()
    except Task.DoesNotExist:
        pass
    return redirect('task_list')
