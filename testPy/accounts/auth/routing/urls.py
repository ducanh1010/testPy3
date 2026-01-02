from django.urls import path, include

from accounts.auth.view.auth_view import login

urlpatterns = [
    path('login/', login()),
    path('api/auth/', include('accounts.routing.auth_urls')),

]
