from urllib import request
from django.contrib import messages
from .forms import StudySessionForm, StudyTaskForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.utils import timezone
from .models import StudySession, StudyTask
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})

@login_required(login_url='login')
def dashboard(request):

    # Get this student's study sessions
    sessions = StudySession.objects.filter(
        user=request.user
    ).order_by('scheduled_date', 'start_time')

    # Get this student's tasks
    tasks = StudyTask.objects.filter(
        user=request.user
    ).order_by('-created_at')

    # Calculate task statistics
    total_tasks = tasks.count()

    completed_tasks = tasks.filter(
        is_completed=True
    ).count()

    pending_tasks = tasks.filter(
        is_completed=False
    ).count()

    # Calculate progress percentage
    if total_tasks > 0:
        progress = round(
            (completed_tasks / total_tasks) * 100
        )
    else:
        progress = 0

    # Get upcoming study sessions
    upcoming_sessions = sessions.filter(
        scheduled_date__gte=timezone.localdate()
    )[:5]

    # Get recent tasks
    recent_tasks = tasks[:5]

    context = {
        'sessions': sessions,
        'upcoming_sessions': upcoming_sessions,
        'recent_tasks': recent_tasks,
        'total_sessions': sessions.count(),
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'progress': progress,
    }

    return render(request, 'dashboard.html', context)

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required(login_url='login')
def add_session(request):
    if request.method == 'POST':
        form = StudySessionForm(request.POST)

        if form.is_valid():
            session = form.save(commit=False)
            session.user = request.user
            session.save()
            messages.success(request, 'Study session added successfully!')
            
            return redirect('my_schedule')
    else:
        form = StudySessionForm()

    return render(request, 'add_session.html', {'form': form})

@login_required(login_url='login')
def my_schedule(request):
    sessions = StudySession.objects.filter(
        user=request.user
    ).order_by('scheduled_date', 'start_time')

    return render(request, 'my_schedule.html', {
        'sessions': sessions
    })
@login_required(login_url='login')
def tasks(request):
    user_tasks = StudyTask.objects.filter(
        user=request.user
    ).order_by('-created_at')

    total_tasks = user_tasks.count()
    completed_tasks = user_tasks.filter(is_completed=True).count()
    pending_tasks = user_tasks.filter(is_completed=False).count()

    context = {
        'tasks': user_tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
    }

    return render(request, 'tasks.html', context)
@login_required(login_url='login')
def delete_session(request, session_id):
     session = get_object_or_404(
        StudySession,
        id=session_id,
        user=request.user
    )

     if request.method == 'POST':
        session.delete()
        messages.success(request, 'Study session deleted successfully!')
        return redirect('my_schedule')

     return redirect('my_schedule')
@login_required(login_url='login')
def add_task(request):
    if request.method == 'POST':
        form = StudyTaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            messages.success(request, 'Task added successfully!')
            return redirect('tasks')

    else:
        form = StudyTaskForm()

    return render(request, 'add_task.html', {'form': form})
@login_required(login_url='login')
def toggle_task(request, task_id):
    task = get_object_or_404(
        StudyTask,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.is_completed = not task.is_completed
        task.save()

    return redirect('tasks')