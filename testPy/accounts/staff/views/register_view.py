from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from accounts.consumer.serializers.account_serializers import ConsumerSerializer
from accounts.consumer.services.consumer_service import ConsumerService
from core.backend.auth.serializers.requests.register_request_serializer import RegisterRequestSerializer


class RegisterApiView(APIView):
    service = ConsumerService()
    serializer_class = ConsumerSerializer

    def post(self, request):
        serializer = RegisterRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            account = self.service.create(**serializer.data)
            serializer = ConsumerSerializer(account)
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
