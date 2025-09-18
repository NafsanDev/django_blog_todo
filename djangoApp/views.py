from django.shortcuts import render
from blog.models import Post
from employees.models import Employee
from todo.models import Task

def home(request):
    employees = Employee.objects.all()
    context = {
        'employees' : employees
    }
    return render(request, 'home.html', context)

def todos(request):
    tasks = Task.objects.filter(is_completed=False).order_by('-updated_at')
    completedTasks = Task.objects.filter(is_completed=True).order_by('-updated_at')
    context = {
        'tasks' : tasks,
        'completedTasks' : completedTasks
    }
    return render(request, 'todo.html', context)
