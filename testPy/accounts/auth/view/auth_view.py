from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from accounts.admin.serializers.login_serializer import LoginSerializer
from accounts.auth.service.auth_service import AuthService


@api_view(['POST'])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    token = AuthService.login(
        serializer.validated_data['username'],
        serializer.validated_data['password']
    )

    if not token:
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    return Response({
        'token': token.key
    })
