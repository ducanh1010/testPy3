from rest_framework import serializers

from accounts.consumer.models import Consumer


class ConsumerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consumer
        fields = '__all__'  # Lấy tất cả fields từ model