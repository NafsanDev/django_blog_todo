from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from todo.models import Task

# Create your views here.
def addTask(request):
    task = request.POST['task']
    Task.objects.create(task = task)
    # Add a success message
    messages.success(request, 'The task added successfully!')
    # Redirect to the same URL
    return redirect('/todos/')

def editTask(request, pk):
    task = get_object_or_404(Task, pk=pk)
    context = {
        'task' : task
    }
    return render(request, 'editTask.html', context)

def updateTask(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.task = request.POST['task']
    task.save()
    messages.success(request, 'The task updated successfully!')
    return redirect('/todos/')

def doneTask(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = True
    task.save()
    messages.success(request, 'The task marks as done!')
    return redirect('/todos/')

def undoneTask(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = False
    task.save()
    messages.success(request, 'The task marks as undone!')
    return redirect('/todos/')

def deleteTask(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    messages.success(request, 'The task deleted successfully!')
    return redirect('/todos/')