from django.urls import path
from . import views

urlpatterns = [

    path('', views.user_login, name='login'),   # login page first
    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),

    path('home/', views.home, name='home'),
    path('add/', views.add_todo, name='add_todo'),
    path('toggle/<int:id>/', views.toggle_todo, name='toggle_todo'),
    path('delete/<int:id>/', views.delete_todo, name='delete_todo'),
    path('clear-completed/', views.clear_completed, name='clear_completed'),
]