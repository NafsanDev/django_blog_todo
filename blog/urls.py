from django.urls import path
from . import views

urlpatterns =[
    path('', views.index, name='bloglist'),
    path('<int:pk>/', views.blogdetail, name='blogdetail'),
    path('category/', views.allcategory, name='allcategory'),
    path('category/<slug:name>/', views.category_detail, name='categorydetail'),
]