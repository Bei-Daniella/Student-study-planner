from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.user_logout, name='logout'),
    path('add-session/', views.add_session, name='add_session'),
    path('my-schedule/', views.my_schedule, name='my_schedule'),
    # path('tasks/', views.tasks, name='tasks'),
    path('tasks/', views.tasks, name='tasks'),
    path('add-task/', views.add_task, name='add_task'),
    path('delete-session/<int:session_id>/', views.delete_session, name='delete_session'),
    path('toggle-task/<int:task_id>/', views.toggle_task, name='toggle_task'),
    
]

