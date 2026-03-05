from django.db import models
from django.contrib.auth.models import User

class FCMToken(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    token = models.CharField(max_length=255)

    def __str__(self):
        return self.token
    

class SaveNotification(models.Model):
    title = models.CharField(max_length=255)
    message = models.TextField()
    #user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class RecieveNotification(models.Model):
    title = models.CharField(max_length=255)
    message = models.TextField()
    token = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Device(models.Model):
    device_type = [
        ('android', 'Android'),
        ('ios', 'iOS'),
        ('web', 'Web'),
    ]
    token = models.CharField(max_length=255, unique=True)
    type = models.CharField(max_length=50, choices=device_type, default='web')  # e.g., 'android', 'ios', 'web'

    def __str__(self):
        return self.token+self.type