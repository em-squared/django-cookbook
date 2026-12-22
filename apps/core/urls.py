from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.index, name='home'),
    path('examples/new/', views.example_create, name='example_create'),
    path('examples/list/', views.example_list, name='example_list'),
    path('examples/<int:id>/edit/', views.example_update, name='example_update'),
    path('projects/', views.projects, name='projects'),
    path('tasks/', views.tasks, name='tasks'),
    path('reports/', views.reports, name='reports'),
]