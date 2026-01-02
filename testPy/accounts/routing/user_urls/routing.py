from django.urls import path
from accounts.views.account_view import (
    LoginAccountAPIView, RegisterApiView,
)

urlpatterns = [
    path('register/', RegisterApiView.as_view()),
    path('login/', LoginAccountAPIView.as_view()),
    # path('account/<int:id>/', AccountDetailAPIView.as_view()),
]
