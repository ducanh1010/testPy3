from django.urls import path
from accounts.views.auth_view import login

urlpatterns = [
    path('login/', login),
]