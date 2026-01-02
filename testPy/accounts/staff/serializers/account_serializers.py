from rest_framework import serializers
from accounts.admin.models.admin import Admin


class Accountserializer(serializers.ModelSerializer):
    # password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = Admin
        fields = ['username', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    # def validate(self, data):
    #     if data['password'] != data['password_confirm']:
    #         raise serializers.ValidationError({"password_confirm": "Mật khẩu xác nhận không khớp."})
    #     return data