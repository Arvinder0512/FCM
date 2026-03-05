from django.contrib import admin
from .models import FCMToken, RecieveNotification, SaveNotification

admin.site.register(FCMToken)
admin.site.register(SaveNotification)
admin.site.register(RecieveNotification)

# Register your models here.
