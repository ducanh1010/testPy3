from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token

class AuthRepository:

    @staticmethod
    def authenticate(username, password):
        return authenticate(username=username, password=password)

    @staticmethod
    def get_or_create_token(user):
        token, _ = Token.objects.get_or_create(user=user)
        return token
