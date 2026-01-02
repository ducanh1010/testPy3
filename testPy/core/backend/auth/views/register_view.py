# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
#
# from accounts.staff.services.account_service import AccountService
# from accounts.consumer.serializers.account_serializers import CosumerSerializer
#
#
# class RegisterApiView(APIView):
#     account_service = AccountService()
#     serializer_class = CosumerSerializer
#
#     def post(self, request):
#
#
#             account = self.account_service.create(username, pw)
#             return Response(
#                 {account},
#                 status=status.HTTP_201_CREATED
#             )
#         except Exception as e:
#             return Response(
#                 {"detail": str(e)},
#                 status=status.HTTP_400_BAD_REQUEST
#             )
