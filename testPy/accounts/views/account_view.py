from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from accounts.serializers.account_serializers import Accountserializer
from accounts.serializers.login_serializer import LoginSerializer
from accounts.services.account_service import AccountService


class RegisterApiView(APIView):
    account_service = AccountService()

    def post(self, request):
        serializer = Accountserializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        username = serializer.validated_data.get('username')
        pw = serializer.validated_data.get('password')
        
        try:
            account = self.account_service.create(username, pw)
            return Response(
                {account},
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

class LoginAccountAPIView(APIView):
    account_service = AccountService()
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data.get('username')
        pw = serializer.validated_data.get('password')

        try:
            is_correct_pw = self.account_service.login(username, pw)
            if is_correct_pw:
                return Response(
                    {"detail": "login_successfully"},
                    status=status.HTTP_200_OK
                )

            return Response(
                {"detail": "account_invalid_credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )
        except Exception as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
