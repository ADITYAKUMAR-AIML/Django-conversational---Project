from django.urls import path

from . import views

urlpatterns = [
    path('Login/', views.loginPage, name='login'),
    path('', views.home, name='home'),
    path('room-page/<str:pk>/', views.room, name='room'),
    path('create-room/', views.createRoom, name='create-room'),
    path('update-room/<str:pk>/', views.updateRoom, name='update-room'),
    path('delete-room/<str:pk>/', views.deleteRoom, name='delete-room'),
    path('CreateAccount/', views.CreateAccount, name='CreateAccount'),
    path('LogOut/', views.LogoutPage, name='logout'),
    path('delete-message/<str:pk>/', views.DeleteMessage, name='delete-message'),
    path('profile-page/<str:pk>/', views.profile_page, name='profile-page'),
]


