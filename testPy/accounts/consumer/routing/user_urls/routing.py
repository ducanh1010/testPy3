from django.urls import path

from accounts.consumer.views.consumer_register_view import RegisterApiView

urlpatterns = [
    path('consumer/register/', RegisterApiView.as_view()),
    #path('consumer/login/', LoginAccountAPIView.as_view()),
]
