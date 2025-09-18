from django.urls import path
from todo import views

urlpatterns = [
    path('addTask', views.addTask, name='addTask'),
    path('edit/<int:pk>/', views.editTask, name='editTask'),
    path('update/<int:pk>/', views.updateTask, name='updateTask'),
    path('doneTask/<int:pk>/', views.doneTask, name='doneTask'),
    path('undoneTask/<int:pk>/', views.undoneTask, name='undoneTask'),
    path('<int:pk>/', views.deleteTask, name='deleteTask'),
    
]