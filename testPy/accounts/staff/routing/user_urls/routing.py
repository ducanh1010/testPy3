
from django.urls import path

from accounts.staff.views.login_view import LoginApiView
from accounts.staff.views.register_view import RegisterApiView



urlpatterns = [
    path('staff/register/', RegisterApiView.as_view()),
    path('staff/login', LoginApiView.as_view()),

    # path('account/<int:id>/', AccountDetailAPIView.as_view()),
]
