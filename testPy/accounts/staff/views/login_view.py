from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from accounts.consumer.serializers.account_serializers import ConsumerSerializer
from accounts.staff.services.account_service import AccountService
from core.backend.auth.serializers.requests.login_request_serializer import LoginRequestSerializer


class LoginApiView(APIView):
    service = AccountService()
    serializer_class = ConsumerSerializer

    def post(self, request):
        serializer = LoginRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            jwt_data = self.service.login(**serializer.data)
            return Response(
                {
                    "access_token": jwt_data['access_token'],
                    "refresh_token": jwt_data['refresh_token'],
                    "exp": jwt_data['exp'],
                },
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
