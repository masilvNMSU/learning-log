from django.urls import path, include
from . import views

app_name = 'users'

urlpatterns = [
    # Built-in auth URLs:
    # /users/login/ , /users/logout/ , /users/password_change/ , etc.
    path('', include('django.contrib.auth.urls')),

    # Custom registration page:
    # /users/register/
    path('register/', views.register, name='register'),
]
