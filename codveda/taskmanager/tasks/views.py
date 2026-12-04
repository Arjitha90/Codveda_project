from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Task
from .forms import RegisterForm, TaskForm


# User registration
def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()
            login(request, user)

            return redirect('dashboard')

    else:
        form = RegisterForm()

    return render(
        request,
        'tasks/register.html',
        {'form': form}
    )


# Dashboard
@login_required
def dashboard(request):

    tasks = Task.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'tasks/dashboard.html',
        {'tasks': tasks}
    )


# Add task
@login_required
def add_task(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)

            task.user = request.user

            task.save()

            messages.success(request, 'Task added successfully!')

            return redirect('dashboard')

    else:
        form = TaskForm()

    return render(
        request,
        'tasks/add_task.html',
        {'form': form}
    )


# Mark task as completed
@login_required
def complete_task(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.completed = True
        task.save()

    return redirect('dashboard')


# Delete task
@login_required
def delete_task(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted!')

    return redirect('dashboard')