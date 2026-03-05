from rest_framework import serializers
from .models import RecieveNotification

class RecieveNotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecieveNotification
        fields = '__all__'